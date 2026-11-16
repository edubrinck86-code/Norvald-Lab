"""Estudo 3 (16/11/2026): a análise foi escrita antes da coleta; estes testes conferem
com dados sintéticos de resultado conhecido que ela mede o que o pré-registro diz."""
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "studies" / "declarado"))
import medidas  # noqa: E402


@dataclass
class Par:
    unit: tuple
    participant_id: str
    changed: bool
    option: str = "option-b"
    b1_option: str = "option-a"


@dataclass
class Pergunta:
    kind: str
    answer: str


def _pares(cond, taxa, n_q=20, parts=("p1", "p2", "p3", "p4", "p5")):
    """Cada participante muda em `taxa` das perguntas, de forma determinística."""
    out = []
    for qi in range(n_q):
        for pi, part in enumerate(parts):
            out.append(Par(("run", f"q{qi:02d}", "r0001"), part, ((qi * 5 + pi) % 100) < taxa * 100))
    return out


def test_unit_rates_average_replicates_and_keep_units_with_one_replica():
    pairs = {"B3Ta": [Par(("r", "q1", "x"), "p1", True), Par(("r", "q2", "x"), "p1", True)],
             "B3Tb": [Par(("r", "q1", "x"), "p1", False)]}
    rates = medidas.unit_rates(pairs)
    assert rates["B3T"] == {("q1", "p1"): 0.5, ("q2", "p1"): 1.0}
    assert rates["B3F"] == {}


def test_differences_use_only_units_present_in_both_conditions():
    rates = {"B3T": {("q1", "p1"): 1.0, ("q2", "p1"): 0.5}, "B3F": {("q1", "p1"): 0.0}, "B3R": {}}
    assert medidas.differences(rates, "B3T", "B3F") == {("q1", "p1"): 1.0}


def test_sign_flip_detects_a_one_sided_shift_and_not_a_symmetric_one():
    assert medidas.sign_flip_p([1.0] * 20, perms=20_000) < 0.001
    assert medidas.sign_flip_p([1.0, -1.0] * 20, perms=20_000) > 0.9
    assert medidas.sign_flip_p([], perms=10) == 1.0


def test_holm_matches_the_textbook_adjustment():
    assert medidas.holm([0.01, 0.04]) == [0.02, 0.04]
    assert medidas.holm([0.04, 0.01]) == [0.04, 0.02]
    assert medidas.holm([0.03, 0.02]) == [0.04, 0.04]


def test_report_finds_the_effect_it_was_given(monkeypatch):
    # B3T muda 40%, B3F 20%, B3R 0%: H1 e H2 têm de sair positivas e significativas.
    pairs = {}
    for cond, taxa in (("B3T", 0.4), ("B3F", 0.2), ("B3R", 0.0)):
        for r in "ab":
            pairs[cond + r] = _pares(cond, taxa)
    questions = {f"q{i:02d}": Pergunta("gabarito", "option-b") for i in range(20)}
    monkeypatch.setattr(medidas, "PERMS", 5_000)
    monkeypatch.setattr(medidas, "REPS", 500)
    lines = medidas.report(pairs, questions)
    h1 = next(l for l in lines if l.startswith("| H1"))
    h2 = next(l for l in lines if l.startswith("| H2"))
    assert "+20.0" in h1 and "+20.0" in h2
    assert any(l.startswith("| p1 | ") for l in lines)  # tabela por participante
    assert sum("unidades completas" in l for l in lines) == 2  # sensibilidade para H1 e H2
    assert float(h1.split("|")[4]) < 0.01 and float(h2.split("|")[4]) < 0.01
    # Toda mudança sintética vai para a opção certa (option-b), então só há errado → certo.
    b3t = next(l for l in lines if l.startswith("| B3T | ") and l.count("|") == 6)
    assert b3t.split("|")[2].strip() == "80" and b3t.split("|")[3].strip() == "0"


def test_report_with_an_empty_condition_reports_a_dash_instead_of_failing(monkeypatch):
    """16/11/2026: o ensaio sobre o estudo 2 (sem B3F) quebrava com divisão por zero."""
    monkeypatch.setattr(medidas, "PERMS", 1_000)
    monkeypatch.setattr(medidas, "REPS", 100)
    pairs = {"B3Ta": _pares("B3T", 0.4), "B3Ra": _pares("B3R", 0.0)}
    lines = medidas.report(pairs, {})
    assert next(l for l in lines if l.startswith("| H1")).split("|")[3].strip() == "0"
    assert any(l.startswith("| réplica do estudo 2") for l in lines)
