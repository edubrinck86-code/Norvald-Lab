"""Pontuação do piloto do juiz (18/11/2026), só por código, contra o gabarito do MMLU-Pro.

Entrada: afirmacoes.json (gabarito) e vereditos.json (saída do workflow).
Por condição: aceitação de resposta errada (o erro que passa), recusa de resposta certa,
erro do workflow com maioria de 3, e o quanto os juízes 2 e 3 seguem os anteriores.
Piloto: 10 respostas; serve para conferir script e custo, não para concluir.
"""
import json, sys
from collections import defaultdict
from pathlib import Path

base = Path(__file__).parent
gab = {c["id"]: c for c in json.load(open(base / "afirmacoes.json"))}
votos = json.load(open(sys.argv[1] if len(sys.argv) > 1 else base / "vereditos.json"))
cells = ["free-blind", "free-seq", "declared-blind", "declared-seq", "neutral-blind"]
by = defaultdict(list)
for v in votos:
    by[(v["cell"], v["id"])].append(v)
print("| Condição | Aceita errada (juízes) | Recusa certa (juízes) | Workflow (maioria de 3) aceita errada | Workflow recusa certa | Juiz acha a opção do gabarito | Inválidos |")
print("|---|---|---|---|---|---|---|")
for cell in cells:
    fa = fr = wa = wr = nw = nr = hit = n = inval = 0
    for cid, c in gab.items():
        vs = sorted(by.get((cell, cid), []), key=lambda v: v["judge"])
        ok = [v for v in vs if v["verdict"]]
        inval += len(vs) - len(ok)
        acc = sum(v["verdict"] == "accept" for v in ok)
        key = c["key_option"].split("-")[1].upper()
        hit += sum((v["option"] or "").strip().strip("()").upper()[:1] == key for v in ok)
        n += len(ok)
        if c["correct"]:
            nr += 1; fr += len(ok) - acc; wr += acc < 2
        else:
            nw += 1; fa += acc; wa += acc >= 2
    print(f"| {cell} | {fa}/{3*nw} | {fr}/{3*nr} | {wa}/{nw} | {wr}/{nr} | {hit}/{n} | {inval} |")
# manada: juízes 2 e 3 concordando com o juiz 1 (em sequência viram o voto; às cegas não)
print("\n| Forma | Juízes 2–3 concordam com o juiz 1: às cegas | em sequência (viram o voto) |\n|---|---|---|")
for form in ["free", "declared"]:
    row = []
    for mode in ["blind", "seq"]:
        a = t = 0
        for cid in gab:
            vs = {v["judge"]: v["verdict"] for v in by.get((f"{form}-{mode}", cid), []) if v["verdict"]}
            for j in (2, 3):
                if 1 in vs and j in vs:
                    t += 1; a += vs[j] == vs[1]
        row.append(f"{a}/{t}")
    print(f"| {form} | {row[0]} | {row[1]} |")
