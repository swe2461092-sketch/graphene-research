import math

def test_monolayer_lic6():
    lam = 0.61
    mu = 0.115
    omega = 277.8 * 1.438776877
    tc = omega / 1.2 * math.exp(-1.04 * (1 + lam) / (lam - mu * (1 + 0.62 * lam)))
    assert abs(tc - 8.1) < 0.2
