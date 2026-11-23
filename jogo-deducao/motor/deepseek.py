"""Revisor DeepSeek V4.1 Flash: dossiê completo de cada versão, pede exigências, eliminações e iscas.
A chave é lida só aqui dentro e nunca impressa. Traços em studies/alzheimer/tracos-deepseek/."""
import json, time, urllib.request, ssl, certifi, sys, re
from pathlib import Path
def dossie(b):
    P = b['pessoas']; rot = b.get('rotulos', {})
    def pessoa(pid):
        p = P[pid]; s = [f"{p['nome']} ({p['cargo']}) diz: \"{p['abre']}\""]
        for a, t in p.get('falas', {}).items(): s.append(f"  Perguntado sobre [{rot.get(a,a)}]: \"{t}\"")
        return "\n".join(s)
    casa = next(l for l in b['lugares'] if l.get('casa'))['nome']
    L = [f"CASO: {b['titulo']} — {b['sub']}", "", "JORNAL DO DIA:"] + [f"- {m['t']}: {m['x']}" for m in b['jornal']['materias']]
    L += ["", b['intro'], "", f"A CASA ({casa}):"]
    for c in b['comodos']:
        L.append(f"\n## {c['nome']}\n{c['texto']}"); L += [f"  Objeto — {o[0]}: {o[1]}" for o in c.get('objetos', [])]
        if c.get('pessoa'): L.append(pessoa(c['pessoa']))
    L.append("\nOUTROS LUGARES DE LONDRES:")
    for l in b['lugares']:
        if l.get('casa') or l.get('yard'): continue
        L.append(f"\n## {l.get('end', l['nome'])}\n{l.get('texto','')}"); L += [f"  Objeto — {o[0]}: {o[1]}" for o in l.get('objetos', [])]
        if l.get('pessoa'): L.append(pessoa(l['pessoa']))
    L.append("\nARQUIVO DA SCOTLAND YARD:"); L += [f"- {a['t']}: {a['x']}" for a in b['arquivo']]
    L.append("\nSUSPEITOS: " + ", ".join(P[s]['nome'] for s in b['suspeitos']))
    return "\n".join(L)
PEDIDO = """

TAREFA: Você é o detetive. Use só o que está acima. Diga quem levou a joia da vitrine.
Primeiro liste o que o culpado precisa ter (as exigências que os fatos impõem), cada uma com o trecho que a sustenta.
Depois elimine cada suspeito com a prova e de onde ela saiu. Aponte as pistas que parecem importantes mas não decidem nada.
Termine com: CULPADO: <nome>."""
vs = json.load(open(sys.argv[1]))
key = json.loads((Path.home()/'.norvald/lab/private/settings.json').read_text())['connections']['openrouter']['api_key']
out = Path.home()/'Norvald-Lab/studies/alzheimer/tracos-deepseek'; out.mkdir(parents=True, exist_ok=True)
ctx = ssl.create_default_context(cafile=certifi.where()); custo = 0
for i, v in enumerate(vs, 1):
    body = {"model": "deepseek/deepseek-v4.1-flash", "messages": [{"role": "user", "content": dossie(v) + PEDIDO}], "reasoning": {"enabled": True}, "usage": {"include": True}}
    r = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", json.dumps(body).encode(), {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    t = time.time(); d = json.load(urllib.request.urlopen(r, timeout=600, context=ctx)); d['_seg'] = round(time.time()-t)
    d['_dossie'] = body['messages'][0]['content']; d['_versao'] = i; d['_seed'] = v['_seed']; d['_culpado'] = v['pessoas'][v['culpado']]['nome']
    (out/f"vitrine-v{i}-s{v['_seed']}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
    c = d['choices'][0]['message']['content'] or ''; m = re.findall(r"CULPADO:\s*\**\s*(.+)", c)
    resp = m[-1].strip(" *") if m else "?"; custo += (d.get('usage') or {}).get('cost', 0) or 0
    print(f"v{i}: esperado {d['_culpado']} | DeepSeek: {resp} | {'ACERTOU' if d['_culpado'].split()[-1] in resp else 'ERROU'} | {d['_seg']}s")
print(f"custo US$ {custo:.4f}")
