"""Verificador do estilo Tempo. Confere cada versão lendo o TEXTO do caso, não só o modelo:
1. solução única: só um suspeito fica sem álibi registrado E consta no cartão de lugares;
2. toda eliminação vem de fonte neutra (objeto em lugar ou cômodo cuja pessoa não é suspeita);
3. todo lugar externo é alcançável: alguma chave do diretório aparece num texto lido antes;
4. sem atalho: cada exigência sozinha deixa mais de um candidato, e o registro que derruba o
   culpado fica fora da casa e do jornal.
"""
import json, re, sys

def mins(t): h, m = t.split(":"); return int(h)*60+int(m)

def verificar(k):
    erros = []
    P, sus, cul = k["pessoas"], k["suspeitos"], k["culpado"]
    nome = {s: P[s]["nome"] for s in sus}
    containers = k["comodos"] + [l for l in k["lugares"] if not l.get("casa") and not l.get("yard")]
    neutros = [c for c in containers if c.get("pessoa") not in sus]
    textos_neutros = [(c["nome"], o[1]) for c in neutros for o in c.get("objetos", [])]
    # janela, lida do livro da casa
    livro = next(o[1] for c in k["comodos"] for o in c["objetos"] if o[0] == "O livro da casa")
    hs = re.findall(r"(\d\d:\d\d): ronda", livro); ini, fim = mins(hs[0]), mins(hs[1])
    cartao = next(o[1] for c in k["comodos"] for o in c["objetos"] if o[0] == "O cartão de lugares")
    jantou = {s: nome[s] in cartao for s in sus}
    alibi = {}
    for s in sus:
        ok = False
        for onde, t in textos_neutros:
            for a, b in re.findall(re.escape(nome[s]) + r": presente das (\d\d:\d\d) às (\d\d:\d\d)", t):
                if mins(a) <= ini and mins(b) >= fim: ok = True
        alibi[s] = ok
    cand = [s for s in sus if not alibi[s] and jantou[s]]
    if cand != [cul]: erros.append(f"solução não única ou errada: {cand}")
    # 2. neutralidade: os textos acima vieram só de contêineres neutros; e o cartão está num cômodo neutro
    for c in containers:
        if c.get("pessoa") in sus:
            for o in c.get("objetos", []):
                if "presente das" in o[1] or o[0] == "O cartão de lugares": erros.append(f"prova decisiva em cômodo de suspeito: {c['nome']}")
    for s in sus:
        if s != cul and not (alibi[s] or not jantou[s]): erros.append(f"{s} não eliminado por fonte neutra")
    # 3. alcance
    vis = [k["jornal"]["materias"][i]["x"] + " " + k["jornal"]["materias"][i]["t"] for i in range(len(k["jornal"]["materias"]))] + [k["intro"]]
    for c in k["comodos"]:
        vis += [c["texto"]] + [o[1] for o in c["objetos"]]
        if c.get("pessoa"): vis += [P[c["pessoa"]]["abre"]] + list(P[c["pessoa"]]["falas"].values())
    pend = [l for l in k["lugares"] if l.get("k")]
    mudou = True
    while mudou:
        mudou = False
        corpo = " ".join(vis).lower()
        for l in list(pend):
            if any(w in corpo for w in l["k"]):
                pend.remove(l); mudou = True
                vis += [l["texto"]] + [o[1] for o in l.get("objetos", [])]
                if l.get("pessoa"): vis += list(P[l["pessoa"]]["falas"].values())
    for l in pend: erros.append(f"lugar inalcançável: {l['nome']}")
    # 1b. tempo de viagem: o culpado sai do registro cedo o bastante para chegar à casa dentro da janela
    rua = k["comodos"][0]["nome"]
    for l in containers:
        for o in l.get("objetos", []):
            for a, b in re.findall(re.escape(nome[cul]) + r": presente das (\d\d:\d\d) às (\d\d:\d\d)", o[1]):
                m = re.search(r"daqui a " + re.escape(rua) + r", (\d+) minutos", l.get("texto", ""))
                if not m: erros.append("sem tempo de viagem no registro do culpado")
                elif mins(b) + int(m.group(1)) > fim - 10: erros.append("culpado não chega à casa a tempo")
    # 1c. quem jantou (saída às 20:00) não pode estar num registro antes de 20:00 + viagem
    for l in containers:
        m = re.search(r"daqui a " + re.escape(rua) + r", (\d+) minutos", l.get("texto", ""))
        if not m: continue
        for o in l.get("objetos", []):
            for s in sus:
                if not jantou[s]: continue
                for a, b in re.findall(re.escape(nome[s]) + r": presente das (\d\d:\d\d) às (\d\d:\d\d)", o[1]):
                    if mins(a) < 20*60 + int(m.group(1)): erros.append(f"{s} chega ao registro antes de poder sair do jantar")
    # 2b. conhecimento sem rota alternativa: a agenda fica no colete do dono
    agenda = next((o[1] for c in k["comodos"] for o in c["objetos"] if o[0] == "A agenda do anfitrião"), "")
    if "colete" not in agenda or "única anotação" not in agenda: erros.append("agenda sem fechar a rota de leitura")
    # 3b. registro de cabriolé precisa dizer que o cocheiro esperou e trouxe o mesmo passageiro
    for l in containers:
        for o in l.get("objetos", []):
            if "cabriolé 31" in o[1] and "esperou à porta" not in o[1]: erros.append("cabriolé sem fechar a saída")
    # 5. concordância: palavra masculina na boca de mulher vira pista falsa (DeepSeek, 23/11)
    for pid, p in P.items():
        if p["nome"].startswith(("Miss", "Mrs")):
            t = " ".join([p["abre"]] + list(p["falas"].values())).lower()
            for w in ("sozinho", "convidado", "indisposto"):
                if re.search(r"\b" + w + r"\b", t): erros.append(f"concordância: {pid} diz '{w}'")
    # 4. atalho
    so_alibi = [s for s in sus if not alibi[s]]; so_jantar = [s for s in sus if jantou[s]]
    if len(so_alibi) < 2: erros.append("atalho: só a exigência do álibi já resolve")
    if len(so_jantar) < 2: erros.append("atalho: só o cartão já resolve")
    casa = " ".join(o[1] for c in k["comodos"] for o in c["objetos"]) + json.dumps(k["jornal"], ensure_ascii=False)
    if re.search(re.escape(nome[cul]) + r": presente", casa): erros.append("atalho: registro do culpado na casa ou no jornal")
    for s in sus:
        if s not in k["elimina"]: erros.append(f"sem texto de eliminação: {s}")
    # isca explicada
    for c in k["comodos"]:
        for o in c["objetos"]:
            if len(o) > 2 and o[2] in ("lama", "vidro", "penhor") and not any(o[2] in P[p]["falas"] for p in P):
                erros.append(f"isca sem explicação: {o[0]}")
    return erros

if __name__ == "__main__":
    vs = json.load(open(sys.argv[1]))
    falhas = 0
    for i, v in enumerate(vs, 1):
        e = verificar(v); falhas += bool(e)
        print(f"versão {i} (semente {v['_seed']}, culpado {v['culpado']}):", "OK" if not e else e)
    sys.exit(1 if falhas else 0)
