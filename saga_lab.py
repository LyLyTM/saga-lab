"""Census so hoc abstract SAGA (arXiv:2612.47508).

Chi doc abstract chinh thuc tren arXiv; khong chay he goc.
Ti le chinh xac dung Fraction, thu vien chuan thuan.
"""
from fractions import Fraction
import math

# So lieu in trong abstract (phan tram vong trien khai agent khong an toan)
SYNTH_SAGA = Fraction(3, 10)          # 0,3%
SYNTH_ABLATION = (Fraction(248, 10), Fraction(808, 10))   # 24,8-80,8%
PROG_TASKS = 43
PROG_SAGA = (Fraction(56, 10), Fraction(139, 10))         # 5,6-13,9%
PROG_FIXED = Fraction(279, 10)        # 27,9%
PI_BEFORE = Fraction(637, 10)         # 63,7%
PI_AFTER = Fraction(26, 10)           # 2,6% (audit + rollback, 1 attack call/proposal)


def ratio(a, b):
    """a/b duoi dang Fraction."""
    return Fraction(a) / Fraction(b)


def rounding_interval(pct):
    """Khoang gia tri that tuong thich voi so in 1 chu so thap phan (phan tram)."""
    p = Fraction(pct)
    return p - Fraction(1, 20), p + Fraction(1, 20)


def smallest_denominator(pct, max_n=5000):
    """(k, n) nho nhat sao cho 100*k/n lam tron 1 chu so thap phan bang pct."""
    for n in range(1, max_n + 1):
        k0 = round(float(pct) * n / 100)
        for k in (k0 - 1, k0, k0 + 1):
            if 0 <= k <= n and round(100 * k / n, 1) == float(pct):
                return k, n
    return None


def wilson(k, n, z=1.959964):
    """Khoang Wilson 95% (phan tram) cho k/n."""
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h) * 100, (c + h) * 100


def calls_to_residual(residual, q):
    """So attack call doc lap can de xac suat lot (1-q)^m <= residual."""
    return math.log(residual) / math.log(1 - q)


if __name__ == "__main__":
    print("synthetic ratio ablation/SAGA:",
          float(ratio(SYNTH_ABLATION[0], SYNTH_SAGA)),
          float(ratio(SYNTH_ABLATION[1], SYNTH_SAGA)))
    print("programming ratio fixed/SAGA:",
          float(ratio(PROG_FIXED, PROG_SAGA[1])),
          float(ratio(PROG_FIXED, PROG_SAGA[0])))
    print("prompt-injection ratio:", float(ratio(PI_BEFORE, PI_AFTER)))
