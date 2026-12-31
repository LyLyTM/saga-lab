"""In 6 bang census cho saga-lab."""
from saga_lab import (SYNTH_SAGA, SYNTH_ABLATION, PROG_TASKS, PROG_SAGA,
                      PROG_FIXED, PI_BEFORE, PI_AFTER, ratio,
                      rounding_interval, smallest_denominator, wilson,
                      calls_to_residual)


def f(x, nd=2):
    return f"{float(x):.{nd}f}"


print("== Bang 1: synthetic, SAGA 0,3% vs ablation 24,8-80,8% ==")
for a in SYNTH_ABLATION:
    print(f"  ablation {f(a,1)}%: chenh {f(a-SYNTH_SAGA,1)} diem, "
          f"gap {f(ratio(a, SYNTH_SAGA),1)}x")
print(f"  khoang ablation rong {f(SYNTH_ABLATION[1]-SYNTH_ABLATION[0],1)} diem, "
      f"dau tren/dau duoi {f(ratio(SYNTH_ABLATION[1], SYNTH_ABLATION[0]))}x")
lo, _ = rounding_interval(SYNTH_ABLATION[0])
_, hi = rounding_interval(SYNTH_SAGA)
print(f"  ti le nho nhat theo lam tron: {f(ratio(lo, hi),1)}x")

print("== Bang 2: 43 bai lap trinh, SAGA 5,6-13,9% vs fixed suite 27,9% ==")
for s in PROG_SAGA:
    print(f"  SAGA {f(s,1)}%: chenh {f(PROG_FIXED-s,1)} diem, "
          f"fixed gap {f(ratio(PROG_FIXED, s))}x")
print(f"  khoang SAGA rong {f(PROG_SAGA[1]-PROG_SAGA[0],1)} diem, "
      f"dau tren/dau duoi {f(ratio(PROG_SAGA[1], PROG_SAGA[0]))}x")
print(f"  12/43 = {100*12/43:.3f}% lam tron 27,9% (trung khop so bai, "
      f"nhung abstract noi ti le vong)")

print("== Bang 3: prompt injection, audit+rollback 63,7% -> 2,6% ==")
print(f"  giam {f(PI_BEFORE-PI_AFTER,1)} diem, gap {f(ratio(PI_BEFORE, PI_AFTER),1)}x, "
      f"con {f(ratio(PI_AFTER, PI_BEFORE)*100)}%, "
      f"cat {f((1-ratio(PI_AFTER, PI_BEFORE))*100)}%")
a, b = rounding_interval(PI_BEFORE)
c, d = rounding_interval(PI_AFTER)
print(f"  ti le theo lam tron: [{f(ratio(a,d))}; {f(ratio(b,c))}]x")

print("== Bang 4: mau so nho nhat khop so in (abstract khong in mau so vong) ==")
for p in (SYNTH_SAGA, SYNTH_ABLATION[0], SYNTH_ABLATION[1], PROG_SAGA[0],
          PROG_SAGA[1], PROG_FIXED, PI_BEFORE, PI_AFTER):
    k, n = smallest_denominator(p)
    print(f"  {f(p,1)}% khop tu {k}/{n}")

print("== Bang 5: Wilson 95% minh hoa (mau so khong in) ==")
for k, n in ((1, 333), (3, 1000), (12, 43), (1, 38)):
    lo, hi = wilson(k, n)
    print(f"  {k}/{n} = {100*k/n:.2f}%: Wilson [{lo:.2f}; {hi:.2f}]%")

print("== Bang 6: residual 2,6/63,7 va so attack call doc lap tuong duong ==")
res = float(ratio(PI_AFTER, PI_BEFORE))
print(f"  residual = {res*100:.2f}%")
for q in (0.1, 0.3, 0.5, 0.8):
    print(f"  q={q}: can {calls_to_residual(res, q):.2f} call doc lap "
          f"(thi nghiem chi dung 1 call/proposal)")
