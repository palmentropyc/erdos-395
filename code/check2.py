"""Problem 395: the examples of section 6 and of remark 3 of PROOF.md, computed from the binomial laws
(floating point; the sum over the tilted block is cut at 8 standard deviations),
and the numerical constants that the proof uses. Exit code 1 if a test fails."""
import sys, math
from fractions import Fraction as Fr
import numpy as np
from math import lgamma, log, exp, pi, sqrt

bad = []
def need(ok, text):
    print(("ok   " if ok else "FAIL ") + text)
    if not ok:
        bad.append(text)

def pmf(N, x):                                       # P(sum of N signs = x)
    if abs(x) > N or (N + x) % 2:
        return 0.0
    k = (N + x) // 2
    return exp(lgamma(N + 1) - lgamma(k + 1) - lgamma(N - k + 1) - N * log(2))

def prob(N1, N2, K, theta, r):                       # K tilted vectors
    c, s, tot = math.cos(theta), math.sin(theta), 0.0
    top = min(K, int(8 * sqrt(K)) + 2); top -= (top - K) % 2
    for T in range(-top, top + 1, 2):
        pt = pmf(K, T)
        x0, y0 = T * c, T * s
        for X in range(math.floor(-x0 - r), math.ceil(-x0 + r) + 1):
            for Y in range(math.floor(-y0 - r), math.ceil(-y0 + r) + 1):
                if (X + x0) ** 2 + (Y + y0) ** 2 <= r * r:
                    tot += pt * pmf(N1, X) * pmf(N2, Y)
    return tot

def example(n, delta, tilt=True):
    k = int(n ** 0.75)
    N2 = 2 * ((n - 2 * k) // 4); N1 = n - N2 - 2 * k
    theta = sqrt(log(n) / k) if tilt else 0.0
    return n * prob(N1, N2, 2 * k, theta, 1 + delta)

for delta in (0.2, 0.05, 0.01):
    h = sqrt(2 * delta + delta ** 2); target = 8 * h / pi
    row = [example(n, delta) / target for n in (10 ** 6 + 1, 10 ** 8 + 1, 10 ** 10 + 1, 10 ** 12 + 1)]
    print("delta", delta, " n P / ((8/pi) h) for n = 1e6, 1e8, 1e10, 1e12 (+1):", " ".join("%.4f" % x for x in row))
    need(abs(row[-1] - 1) < 0.05, "limit (8/pi) sqrt(2 delta + delta^2), delta = %g" % delta)
v = example(10 ** 10 + 1, 0.01, tilt=False) * pi / 8
need(abs(v - 1) < 0.01, "control: without the tilt the limit is 8/pi, not small (quotient %.4f)" % v)

# --- the example of remark 3 (three directions, sin(theta/2) = 1/(2q))
def small_sums(q, r):                                # all (T0,T1,T2), T0 odd, T1, T2 even, |T1| <= 8q, with |sigma| <= r
    s = 1 / (2 * q); c = sqrt(1 - s * s); out = set()
    for T1 in range(-8 * q, 8 * q + 1, 2):
        for z in range(-5, 6, 2):
            T0 = z - T1
            y = (T1 - T0) * s
            for T2 in range(2 * round(-y / 2) - 4, 2 * round(-y / 2) + 5, 2):
                if (z * c) ** 2 + (y + T2) ** 2 <= r * r:
                    out.add((T0, T1, T2))
    return out

for q in (2, 3, 5, 8, 31):
    edge = sqrt(1 + 2 / q ** 2)
    good = {(z + q * t, -q * t, t) for z in (1, -1) for t in range(-8, 9, 2)}
    need(small_sums(q, edge - 1e-9) == good, "remark 3, q = %d: only +-u_0 in the disc below the critical radius" % q)
    need(len(small_sums(q, edge + 1e-9)) > len(good), "control: other points at the critical radius, q = %d" % q)

for q in (3, 31):
    row = []
    for n in (10 ** 5 + 1, 10 ** 7 + 1, 10 ** 9 + 1):
        N1 = 2 * (int(n ** 0.75) // 2); N2 = 2 * ((n - N1) // 4); N0 = n - N1 - N2
        m = int(8 * sqrt(N1) / q) + 2; m += m % 2
        P1 = sum(pmf(N0, 1 + q * t) * pmf(N1, -q * t) * pmf(N2, t) for t in range(-m, m + 1, 2))
        row.append(2 * n * P1 * pi * q / 8)
    print("remark 3, q =", q, " n P(sigma = +-u_0) / (8/(pi q)) for n = 1e5, 1e7, 1e9 (+1):", " ".join("%.4f" % x for x in row))
    need(abs(row[-1] - 1) < 0.02, "limit 8/(pi q), q = %d" % q)

# --- constants of the proof
P = pi
sinc = lambda t: math.sin(t) / t
need(sinc(2 ** -.5) ** 4 >= .71 ** 2 and sinc(2 ** -.5) ** 2 >= .71, "Lemma 1: sinc^2 factor")
need(.71 / (4 * P ** 2) * .5 * P / 2 >= 1 / 71 and Fr(71, 2) <= 36, "Lemma 1: constants 71 and 36")
need(1.53 * 72 ** 2 / 2600 ** 2 <= 1 / 800 and (P ** 2 / 8) ** 2 <= 1.53, "Lemma 3: constant C = 2600")
need((1 - 1 / 400) / (8 * P) >= .0396 and .0396 - .01 >= 1 / 40, "Lemma 3: constant 1/40")
need(Fr(1, 36) - 0 == Fr(1, 18) - Fr(1, 36) and 36 * 36 == 1296 and 72 // 36 == 2, "Lemma 3: first case")
kL = Fr(1, 1000)
need(kL ** 2 + 2 * kL < Fr(1, 320), "section 5 (i)")
need(2 * float(kL) ** 2 + 2 * sqrt(2) * float(kL) < 1 / 320, "section 5 (ii)")
need(4 * Fr(1, 3) <= Fr(3, 2), "section 5, case A <= tau")
need(abs(8 * sqrt(2) / P - 3.6013) < 1e-4, "8 sqrt 2 / pi = %.4f" % (8 * sqrt(2) / P))

if bad:
    print("FAILED:", len(bad)); sys.exit(1)
print("check2: all tests passed")
