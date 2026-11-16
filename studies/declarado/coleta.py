"""Coleta do estudo 3 (item declarado × campo lateral), pré-registro em studies/declarado/.

Para cada uma das 61 perguntas do MMLU-Pro não unânimes em B1, deriva da B1 já coletada
em conf2-mmlu (11/11/2026) seis experimentos, duas réplicas independentes de cada condição:
- B3R (self): o próprio item declarado na lista de itens (como o B3);
- B3F (self_side): os mesmos itens e relações, no campo lateral own_previous_answer;
- B3T (self_text): o mesmo conteúdo em texto, no campo lateral.
As réplicas a e b são experimentos separados a partir da mesma B1 (o runner pareia cada
repetição derivada com a repetição de mesmo índice da B1, e a B1 tem uma só).

Ordem: os 366 experimentos são embaralhados com semente fixa, para que as condições se
alternem no tempo e uma deriva do provedor durante a coleta não caia sobre uma condição só.

Duas travas:
- REGISTRO_OSF: o script recusa rodar enquanto o registro aprovado não for preenchido aqui
  (no estudo 2 a coleta começou antes da aprovação; não repetir);
- custo: para de abrir experimentos quando o custo somado passa de LIMITE_USD.
Uso: .venv/bin/python studies/declarado/coleta.py ~/.norvald/lab
"""
import asyncio
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "herd" / "exploratorio"))
from b3l_coleta import contested  # noqa: E402  mesmas perguntas dos estudos 1 e 2

from norvald_lab.cli import derive_spec
from norvald_lab.herd.specs import experiment_id
from norvald_lab.runner import ExperimentRunner

REGISTRO_OSF = None  # preencher com o id do registro aprovado antes de coletar
SOURCE, TARGET = "conf2-mmlu", "d3-mmlu"
CONDITIONS = tuple((f"{c}{r}", e) for c, e in (("B3R", "self"), ("B3F", "self_side"), ("B3T", "self_text")) for r in "ab")
SEED = 20261116
PARALLEL = 3
LIMITE_USD = 2.50


def custo(root: Path) -> float:
    total = 0.0
    for obs_file in (root / "experiments").glob(f"{TARGET}-*/raw/*/observations.jsonl"):
        for line in obs_file.read_text(encoding="utf-8").splitlines():
            usage = ((json.loads(line).get("result") or {}).get("metadata") or {}).get("raw_usage") or {}
            total += usage.get("cost") or 0
    return total


def plano(root: Path) -> list[tuple[str, str, str]]:
    jobs = [(q, c, e) for q in contested(root, SOURCE) for c, e in CONDITIONS]
    random.Random(SEED).shuffle(jobs)
    return jobs


async def main(root: Path) -> None:
    if not REGISTRO_OSF:
        raise SystemExit("Registro do OSF ainda não aprovado: preencha REGISTRO_OSF antes de coletar.")
    runner = ExperimentRunner(root)
    slots = asyncio.Semaphore(PARALLEL)
    report = []

    async def one(question, cond, exposure):
        new = experiment_id(TARGET, question, cond)
        if (root / "experiments" / new).exists():
            report.append((new, "já existia"))
            return
        async with slots:
            gasto = custo(root)
            if gasto > LIMITE_USD:
                report.append((new, f"parado pela trava de custo (US$ {gasto:.2f})"))
                print(report[-1], flush=True)
                return
            try:
                spec = derive_spec(root, experiment_id(SOURCE, question, "B1"), new, exposure, cond)
                result = await runner.run(runner.prepare(spec), allow_live=True)
                report.append((new, result["status"]))
            except ValueError as exc:
                report.append((new, "bloqueado: " + str(exc)[:200]))
            print(report[-1], flush=True)

    jobs = plano(root)
    print(f"{len(jobs)} experimentos, registro {REGISTRO_OSF}", flush=True)
    await asyncio.gather(*(one(*j) for j in jobs))
    print("fim:", sum(s == "complete" for _, s in report), "completos de", len(report), f"custo US$ {custo(root):.4f}", flush=True)


if __name__ == "__main__":
    asyncio.run(main(Path(sys.argv[1]).expanduser()))
