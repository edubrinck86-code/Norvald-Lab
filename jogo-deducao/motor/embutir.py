"""Embute as versões geradas em londres.html (entre os marcadores GERADOS)."""
import json, re, sys
vs = json.load(open(sys.argv[1]))
for v in vs: v.pop("_modelo", None)
pai = {"titulo": "A vitrine da biblioteca", "nivel": "Terceiro caso", "resumo": vs[0]["resumo"], "versoes": vs}
p = "londres.html"; s = open(p).read()
s = re.sub(r"/\*GERADOS-INI\*/.*?/\*GERADOS-FIM\*/", lambda m: "/*GERADOS-INI*/CASOS.vitrine=" + json.dumps(pai, ensure_ascii=False) + ";/*GERADOS-FIM*/", s, flags=re.S)
open(p, "w").write(s)
