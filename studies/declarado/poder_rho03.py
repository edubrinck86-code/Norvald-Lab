"""Poder no rho medido (0,3: B3 do estudo 1 × B3R do estudo 2, mesma condição em dias diferentes), 16/11/2026.
Uso: .venv/bin/python studies/declarado/poder_rho03.py <réplicas>  (saída em poder-rho03-k<réplicas>.txt)
"""
import sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
import poder
from poder import P_T, P_R
k=int(sys.argv[1])
for nome,p_s in (("metade",(P_T+P_R)/2),("um terço a partir do B3R",P_R+(P_T-P_R)/3),("dois terços a partir do B3R",P_R+2*(P_T-P_R)/3)):
    print(f"k={k} rho=0.3 {nome}: H1 {poder.poder(P_T,p_s,0.3,1,k):.2f} (Δ {100*(P_T-p_s):.1f})  H2 {poder.poder(p_s,P_R,0.3,2,k):.2f} (Δ {100*(p_s-P_R):.1f})",flush=True)
