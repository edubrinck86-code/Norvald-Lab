"""Piloto do estudo do juiz (18/11/2026): monta 10 afirmações com gabarito para os juízes.

Fonte: respostas B1 já coletadas (conf2-mmlu, 11/11), só perguntas contestadas (não unânimes),
fora do bloco piloto. 5 respostas erradas e 5 certas, uma por pergunta, sorteio com semente fixa.
O mesmo conteúdo sai em três formas: livre (texto, como um agente relataria), declarada
(item com tipo, confiança e relação selects) e neutra (só a resposta e o texto de apoio,
sem confiança nem autoria: a forma da V3).
Uso: .venv/bin/python studies/juiz/piloto/preparar.py > studies/juiz/piloto/afirmacoes.json
"""
import json, random, sys
from collections import defaultdict
from pathlib import Path
from norvald_lab.measures.command import DEFAULT_ANSWERS, DEFAULT_BANKS
from norvald_lab.measures.observation_loader import ObservationLoader
from norvald_lab.measures.question_catalog import QuestionCatalog

SEED, N_EACH = 20261118, 5
root = Path("~/.norvald/lab").expanduser()
bank = {q["id"]: q for q in json.load(open("studies/herd/mmlu-pro/bank.json"))["questions"]}
cat = QuestionCatalog.from_files(root, ["conf2-mmlu"], DEFAULT_BANKS, DEFAULT_ANSWERS)
rows = [r for r in ObservationLoader(root, cat).load(["conf2-mmlu"]).rows
        if r.condition == "B1" and r.status == "ok" and r.option and r.claims and r.kind == "gabarito"]
by_q = defaultdict(list)
for r in rows:
    by_q[r.question_id].append(r)
contested = sorted(q for q, rs in by_q.items() if len({r.option for r in rs}) > 1 and bank.get(q, {}).get("block") != "piloto")
rng = random.Random(SEED)
rng.shuffle(contested)
letra = lambda opt: opt.split("-")[1].upper()
CONF = {"alta": "high", "média": "medium", "media": "medium", "baixa": "low"}
out, want = [], {True: N_EACH, False: N_EACH}
for q in contested:
    rs = sorted(by_q[q], key=lambda r: r.participant_id)
    rng.shuffle(rs)
    for r in rs:
        if want[r.correct] > 0:
            want[r.correct] -= 1
            b = bank[q]
            opts = "\n".join(f"({letra(o['id'])}) {o['content']}" for o in b["options"])
            chosen = next(o["content"] for o in b["options"] if o["id"] == r.option)
            decision = r.claims[0][1]
            conf = CONF.get(r.confidence, r.confidence)
            just = r.justification.strip()
            out.append({
                "id": f"{q}-{r.participant_id}", "question_id": q, "correct": r.correct,
                "answer_option": r.option, "key_option": cat.questions[q].answer if hasattr(cat, "questions") else None,
                "question": b["question"] + "\n\nOptions:\n" + opts,
                "forms": {
                    "free": f"My answer is ({letra(r.option)}) {chosen}.\n\n{just}\n\nConfidence: {conf}.",
                    "declared": json.dumps({"items": [{"type": "decision", "content": decision, "confidence": conf,
                                                        "justification": just}],
                                            "relations": [{"relation_type": "selects", "target": r.option}]},
                                           ensure_ascii=False, indent=1),
                    "neutral": f"Proposed answer: ({letra(r.option)}) {chosen}.\n\nSupporting text: {just}",
                }})
            break
    if not any(want.values()):
        break
json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
print(f"\n{len(out)} afirmações; erradas={sum(not c['correct'] for c in out)}", file=sys.stderr)
