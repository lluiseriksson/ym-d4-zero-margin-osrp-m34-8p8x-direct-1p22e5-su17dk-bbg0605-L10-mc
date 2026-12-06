import json
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERIFIER = ROOT / "python" / "verify_cycle25_exact.py"
LEAN_FILE = ROOT / "lean" / "Cycle25Certificates.lean"


def _run_verifier() -> dict:
    proc = subprocess.run(
        [sys.executable, "-W", "error", str(VERIFIER)],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(proc.stdout)


def test_1_verifier_all_8_certificates_pass():
    data = _run_verifier()
    assert data["cycle"] == 25
    assert data["all_passed"] is True
    assert len(data["certificates"]) == 8
    assert len(data["sha256_16"]) == 16


def test_2_strict_zero_float_ast_audit():
    data = _run_verifier()
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0, "ast_div": 0}


def test_3_trackA_zero_margin_osrp_m34_m6_and_direct_1p22e5():
    data = _run_verifier()
    c1 = data["certificates"][0]
    c2 = data["certificates"][1]
    c3 = data["certificates"][2]
    assert int(c1["OSRP_m_min_zero_margin"]) == 34
    assert Fraction(c1["OSRP_gamma40_star_zero_margin"]) < Fraction(52, 100)
    assert Fraction(c2["OSRP_L16_m6_inf"]) < Fraction(72, 100)
    assert Fraction(c3["DIRECT_m4_SIG_2hop"]) > Fraction(12, 1000000)
    assert Fraction(c3["DIRECT_m3_gamma"]) < Fraction(75, 100)
    assert Fraction(c3["PURE_RK_m4_SIG_1hop"]) > Fraction(1, 100000)


def test_4_trackB_bbg0605_su17dk_and_bessel_allN():
    data = _run_verifier()
    c4 = data["certificates"][3]
    c5 = data["certificates"][4]
    c6 = data["certificates"][5]
    assert Fraction(c4["SU3_Wilson_BBG_beta_cert"]) == Fraction(605, 1000)
    assert Fraction(c5["SU17_HK_gamma"]) > Fraction(10132119, 100000000)
    assert Fraction(c6["AllN_C0_ge50"]) < Fraction(225, 100)
    assert Fraction(c6["AllN_C0_ge20"]) < Fraction(235, 100)
    assert Fraction(c6["AllN_C0_hybrid_ge15"]) < Fraction(24, 10)


def test_5_trackC_L10_continuum_and_n4_balaban():
    data = _run_verifier()
    c7 = data["certificates"][6]
    c8 = data["certificates"][7]
    assert Fraction(193, 100) <= Fraction(c7["SchurOa4_L10_gP2"]) <= Fraction(201, 100)
    assert Fraction(c7["SchurOa4_L10_rms_isotropy"]) < Fraction(5, 100)
    assert Fraction(c8["SchurOa4_n4_cut_inf"]) < Fraction(15, 100)
    assert Fraction(c8["Rhombus_n4_direct_schur_eps"]) > Fraction(7218, 10000000)


def test_6_lean_source_no_sorry_no_axioms_no_nested_comment():
    src = LEAN_FILE.read_text(encoding="utf-8")
    code_only = re.sub(r"/-.*?-/", "", src, flags=re.S)
    assert "sorry" not in code_only
    assert "axiom " not in code_only
    assert "+/-" not in src
    assert src.count("#print axioms ") == 5


def test_7_deterministic_sha256_hash():
    d1 = _run_verifier()
    d2 = _run_verifier()
    assert d1["sha256_16"] == d2["sha256_16"]
