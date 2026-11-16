"""Poder do estudo 3 por simulação, com o teste do pré-registro (medidas.sign_flip_p). 16/11/2026.

Gerador: 284 unidades (os pares válidos do estudo 2 no MMLU-Pro). Taxas por condição tiradas
do estudo 2: B3T 13,6% e B3R 4,5%. B3F entre as duas: o cenário "metade" põe B3F no meio
(efeito de ~4,5 pontos em cada contraste); "um terço" põe 1/3 do caminho a partir de B3R
(H1 ~6 pontos, H2 ~3 pontos). A réplica b repete a réplica a com probabilidade rho (mesmo
modelo, mesma pergunta) e, senão, é sorteada de novo. Condições independentes entre si
dentro da unidade (no estudo 2, só 5 unidades mudaram nas duas). Poder = P(p < 0,025),
o limiar de Holm para o primeiro teste, portanto conservador.
Uso: .venv/bin/python studies/declarado/poder.py [réplicas por condição, padrão 2]
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from medidas import sign_flip_p  # noqa: E402

N, SIMS, PERMS = 284, 300, 1000
P_T, P_R = 0.136, 0.045


def replicas(rng, p, rho, k=2):
    """Fração de k réplicas que mudaram; cada réplica após a 1ª repete a 1ª com probabilidade rho."""
    first = rng.random() < p
    reps = [first] + [first if rng.random() < rho else rng.random() < p for _ in range(k - 1)]
    return sum(reps) / k


def poder(p_x, p_y, rho, seed, k=2):
    rng = random.Random(seed)
    hits = 0
    for s in range(SIMS):
        d = [replicas(rng, p_x, rho, k) - replicas(rng, p_y, rho, k) for _ in range(N)]
        hits += sign_flip_p(d, perms=PERMS, seed=seed + s) < 0.025
    return hits / SIMS


if __name__ == "__main__":
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    print(f"réplicas por condição: {k}", flush=True)
    for nome, p_s in (("metade", (P_T + P_R) / 2), ("um terço", P_R + (P_T - P_R) / 3)):
        for rho in (0.0, 0.5, 0.8):
            h1, h2 = poder(P_T, p_s, rho, 1, k), poder(p_s, P_R, rho, 2, k)
            print(f"{nome:9s} rho={rho:.1f}  H1 (B3T−B3F {100*(P_T-p_s):.1f} pts): {h1:.2f}   H2 (B3F−B3R {100*(p_s-P_R):.1f} pts): {h2:.2f}", flush=True)
