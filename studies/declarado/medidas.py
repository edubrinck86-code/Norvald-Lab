"""Medidas do estudo 3 (pré-registro: studies/declarado/preregistration-en.md). Escrito antes da coleta.

Unidade de análise: participante × pergunta (61 perguntas do MMLU-Pro não unânimes em B1).
Para cada condição X e unidade u, m_X(u) = fração de réplicas válidas (a, b) em que a opção
difere da opção de B1. Num contraste X − Y, d(u) = m_X(u) − m_Y(u), só para as unidades com
pelo menos uma réplica válida nas duas condições.

H1 (confirmatória, formato): B3T − B3F. H2 (confirmatória, status): B3F − B3R.
Teste: permutação por troca de sinal de d(u), bilateral, estatística = média de d, 100.000
sorteios com semente fixa; p = (1 + #{|T*| ≥ |T|}) / (1 + sorteios). Holm sobre H1 e H2.
Estimativa: média de d em pontos percentuais, IC 95% por bootstrap de perguntas (20.000).
Robustez (relatada, sem decidir): o mesmo teste com d médio por pergunta (61 unidades); e o
mesmo teste só nas unidades válidas nas três condições (perdas desiguais entre condições).
Descritivo: B3T − B3R (réplica do estudo 2), taxas por condição, concordância entre réplicas,
taxas por participante (modelo) e o destino das mudanças nas perguntas com gabarito.
Uso: .venv/bin/python studies/declarado/medidas.py ~/.norvald/lab studies/declarado/resultados.md
"""
import random
import sys
from collections import defaultdict
from dataclasses import replace
from pathlib import Path

from norvald_lab.measures.aw9vf.pair_outcome_index import PairOutcomeIndex
from norvald_lab.measures.aw9vf.unanimous_filter import UnanimousFilter
from norvald_lab.measures.command import DEFAULT_ANSWERS, DEFAULT_BANKS
from norvald_lab.measures.observation_loader import ObservationLoader
from norvald_lab.measures.observation_table import ObservationTable
from norvald_lab.measures.question_catalog import QuestionCatalog

SOURCE, TARGET = "conf2-mmlu", "d3-mmlu"
CONDITIONS = ("B3R", "B3F", "B3T")
REPLICAS = ("a", "b")
CONFIRMATORY = (("H1 formato", "B3T", "B3F"), ("H2 status", "B3F", "B3R"))
DESCRIPTIVE = (("réplica do estudo 2", "B3T", "B3R"),)
PERMS, REPS, SEED = 100_000, 20_000, 20261116


def unit_rates(pairs_by_condition: dict[str, list]) -> dict[str, dict[tuple, float]]:
    """{condição: {(pergunta, participante): fração de réplicas em que mudou}}."""
    out = {}
    for cond in CONDITIONS:
        hits = defaultdict(list)
        for rep in REPLICAS:
            for p in pairs_by_condition.get(cond + rep, []):
                hits[(p.unit[1], p.participant_id)].append(1.0 if p.changed else 0.0)
        out[cond] = {u: sum(v) / len(v) for u, v in hits.items()}
    return out


def differences(rates: dict, x: str, y: str) -> dict[tuple, float]:
    return {u: rates[x][u] - rates[y][u] for u in rates[x].keys() & rates[y].keys()}


def sign_flip_p(values: list[float], perms: int | None = None, seed: int = SEED) -> float:
    perms = perms or PERMS
    if not values:
        return 1.0
    observed = abs(sum(values))
    rng = random.Random(seed)
    extreme = 0
    for _ in range(perms):
        if abs(sum(v if rng.random() < 0.5 else -v for v in values)) >= observed - 1e-12:
            extreme += 1
    return (1 + extreme) / (1 + perms)


def holm(pvalues: list[float]) -> list[float]:
    order = sorted(range(len(pvalues)), key=lambda i: pvalues[i])
    adjusted, running = [0.0] * len(pvalues), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(pvalues) - rank) * pvalues[i]))
        adjusted[i] = running
    return adjusted


def bootstrap_ci(diffs: dict[tuple, float], reps: int | None = None, seed: int = SEED) -> tuple[float, float, float]:
    """Média de d (pontos) e IC 95% percentil, reamostrando perguntas."""
    reps = reps or REPS
    by_q = defaultdict(list)
    for (q, _), d in diffs.items():
        by_q[q].append(d)
    keys = sorted(by_q)
    est = 100 * sum(diffs.values()) / len(diffs)
    rng = random.Random(seed)
    stats = []
    for _ in range(reps):
        vals = [d for q in (rng.choice(keys) for _ in keys) for d in by_q[q]]
        stats.append(100 * sum(vals) / len(vals))
    stats.sort()
    return est, stats[int(0.025 * reps)], stats[int(0.975 * reps) - 1]


def per_question(diffs: dict[tuple, float]) -> list[float]:
    by_q = defaultdict(list)
    for (q, _), d in diffs.items():
        by_q[q].append(d)
    return [sum(v) / len(v) for v in by_q.values()]


def load_pairs(root: Path) -> dict[str, list]:
    catalog = QuestionCatalog.from_files(root, [SOURCE, TARGET], DEFAULT_BANKS, DEFAULT_ANSWERS)
    loader = ObservationLoader(root, catalog)
    main = loader.load([SOURCE])
    # As derivadas entram na unidade da pergunta de origem, como condições a mais.
    rows = main.rows + tuple(replace(r, run=SOURCE) for r in loader.load([TARGET]).rows)
    table = UnanimousFilter().without_unanimous(ObservationTable(rows, main.questions, (SOURCE,)))
    names = tuple(c + r for c in CONDITIONS for r in REPLICAS)
    index = PairOutcomeIndex(table, conditions=names)
    return {n: list(index.of_condition(n)) for n in names}, table.questions


def outcomes(pairs: list, questions: dict) -> tuple[int, int, int, int]:
    """(errado→certo, certo→errado, errado→outro errado, pares com gabarito)."""
    wc = cw = ww = n = 0
    for p in pairs:
        q = questions.get(p.unit[1])
        if not q or q.kind != "gabarito":
            continue
        n += 1
        if p.changed:
            if p.option == q.answer:
                wc += 1
            elif p.b1_option == q.answer:
                cw += 1
            else:
                ww += 1
    return wc, cw, ww, n


def report(pairs_by_condition: dict, questions: dict) -> list[str]:
    rates = unit_rates(pairs_by_condition)
    lines = ["| Condição | Taxa de mudança (réplicas juntas) | Unidades | Concordância entre réplicas |", "|---|---|---|---|"]
    for c in CONDITIONS:
        a = {(p.unit[1], p.participant_id): p.changed for p in pairs_by_condition.get(c + "a", [])}
        b = {(p.unit[1], p.participant_id): p.changed for p in pairs_by_condition.get(c + "b", [])}
        both = a.keys() & b.keys()
        agree = f"{sum(a[u] == b[u] for u in both) / len(both):.3f} (n={len(both)})" if both else "—"
        r = rates[c]
        lines.append(f"| {c} | {100 * sum(r.values()) / len(r):.1f}% | {len(r)} | {agree} |" if r else f"| {c} | — | 0 | — |")
    lines += ["", "| Contraste | d médio (pontos) [IC 95%] | Unidades | p (troca de sinal) | p Holm | Robustez: p por pergunta |", "|---|---|---|---|---|---|"]
    conf = [(name, x, y, differences(rates, x, y)) for name, x, y in CONFIRMATORY]
    raw = [sign_flip_p(list(d.values())) for *_, d in conf]
    for (name, x, y, d), p, ph in zip(conf, raw, holm(raw)):
        if not d:  # sem unidades nas duas condições (coleta incompleta): relata, não quebra
            lines.append(f"| {name}: {x} − {y} | — | 0 | — | — | — |")
            continue
        est, lo, hi = bootstrap_ci(d)
        lines.append(f"| {name}: {x} − {y} | {est:+.1f} [{lo:+.1f}; {hi:+.1f}] | {len(d)} | {p:.5f} | {ph:.5f} | {sign_flip_p(per_question(d)):.5f} |")
    # Sensibilidade (pré-registrada, não decide): só as unidades válidas nas três condições, para o
    # caso de as perdas por limite de taxa ou resposta inválida diferirem entre condições.
    complete = set.intersection(*(set(rates[c]) for c in CONDITIONS)) if all(rates[c] for c in CONDITIONS) else set()
    for name, x, y in CONFIRMATORY:
        d = {u: v for u, v in differences(rates, x, y).items() if u in complete}
        if d:
            est, lo, hi = bootstrap_ci(d)
            lines.append(f"| {name}, só unidades completas (sensibilidade): {x} − {y} | {est:+.1f} [{lo:+.1f}; {hi:+.1f}] | {len(d)} | {sign_flip_p(list(d.values())):.5f} | — | — |")
    for name, x, y in DESCRIPTIVE:
        d = differences(rates, x, y)
        if d:
            est, lo, hi = bootstrap_ci(d)
            lines.append(f"| {name} (descritivo): {x} − {y} | {est:+.1f} [{lo:+.1f}; {hi:+.1f}] | {len(d)} | {sign_flip_p(list(d.values())):.5f} | — | — |")
    lines += ["", "| Participante | " + " | ".join(CONDITIONS) + " |", "|---" * (len(CONDITIONS) + 1) + "|"]
    for part in sorted({u[1] for c in CONDITIONS for u in rates[c]}):
        cells = []
        for c in CONDITIONS:
            vals = [v for u, v in rates[c].items() if u[1] == part]
            cells.append(f"{100 * sum(vals) / len(vals):.1f}% (n={len(vals)})" if vals else "—")
        lines.append(f"| {part} | " + " | ".join(cells) + " |")
    lines += ["", "| Condição | Errado → certo | Certo → errado | Errado → outro errado | Pares com gabarito |", "|---|---|---|---|---|"]
    for c in CONDITIONS:
        wc, cw, ww, n = outcomes([p for r in REPLICAS for p in pairs_by_condition.get(c + r, [])], questions)
        lines.append(f"| {c} | {wc} | {cw} | {ww} | {n} |")
    return lines


def main(root: Path, out: Path) -> None:
    pairs, questions = load_pairs(root)
    lines = ["# Estudo 3: item declarado × campo lateral — resultados", "",
             f"Gerado por `studies/declarado/medidas.py`. 61 perguntas do MMLU-Pro não unânimes em B1; duas réplicas por condição. "
             f"Troca de sinal com {PERMS} sorteios, bootstrap de perguntas com {REPS} réplicas, semente {SEED}.", ""]
    lines += report(pairs, questions)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main(Path(sys.argv[1]).expanduser(), Path(sys.argv[2]))
