"""Problem 395, radius slightly larger than 1: tests of the lemmas of PROOF.md.
Nothing in the proof depends on this program. Exit code 1 if a test fails."""
import sys, math, itertools
import numpy as np

rng = np.random.default_rng(395)
bad = []

def need(ok, text):
    print(("ok   " if ok else "FAIL ") + text)
    if not ok:
        bad.append(text)

def config(n, kind):
    if kind == 0:
        a = rng.uniform(0, np.pi, n)
    elif kind == 1:
        base = rng.uniform(0, np.pi, rng.integers(1, 4))
        a = base[rng.integers(0, len(base), n)] + rng.normal(size=n) * 10 ** rng.uniform(-4, 0)
    elif kind == 2:
        a = np.concatenate([[0], np.repeat(0.05 ** np.arange(1, n // 2 + 1), 2)])
    elif kind == 3:
        a = np.concatenate([[0], np.repeat(rng.uniform(.1, .9) ** np.arange(1, n // 2 + 1), 2)]) + rng.uniform(0, 3)
    elif kind == 4:
        a = np.cumsum(10 ** rng.uniform(-4, 0, n))
    else:
        a = np.where(rng.random(n) < .5, 0, np.pi / 2) + np.where(rng.random(n) < .5, 0, rng.normal(size=n) * 10 ** rng.uniform(-3, -.5))
    return np.sort(np.mod(a, np.pi))

def gaps(a):
    g = np.empty(len(a))
    g[1:] = np.diff(a)
    g[0] = a[0] + np.pi - a[-1]
    return g

def costs(g):
    n = len(g)
    m = (n - 1) // 2
    return [sum(g[(i + 2 * j) % n] ** 2 for j in range(1, m + 1)) for i in range(n)]

def norms(v):
    s = np.zeros(1, complex)
    for z in v:
        s = np.concatenate([s + z, s - z])
    return np.abs(s)

SIZES = [3, 5, 7, 9, 11, 13]

# --- inequality (2) and Lemma 2, with the control "largest cost instead of smallest"
low, low_control, viol2 = 1e9, 1e9, 0
for t in range(30000):
    n = int(rng.choice(SIZES)); m = (n - 1) // 2
    g = gaps(config(n, t % 6)); A = costs(g)
    for which in (min, max):
        i = A.index(which(A))
        h = np.array([g[(i + k) % n] for k in range(1, n + 1)])     # h[k-1] = g_k
        al = np.cumsum(h)[:-1]
        ell = h[1:-1:2]; odd = h[0::2]                              # odd[i-1] = g_{2i-1}, i = 1..m+1
        if which is min:
            c1 = np.cumsum(odd[:m] ** 2) - np.cumsum(ell ** 2)
            c2 = np.cumsum((odd[1:] ** 2)[::-1]) - np.cumsum((ell ** 2)[::-1])
            viol2 += (c1.min() < -1e-12) or (c2.min() < -1e-12)
        v = np.exp(1j * al); d = v[1::2] - v[0::2]
        L = rng.random(m) < rng.choice([.3, .6, 1.1])
        AL = float((ell[L] ** 2).sum())
        if AL < 1e-9:
            continue
        q = (1 - abs(1 + d[L].sum())) / AL
        if which is min:
            low = min(low, q)
        else:
            low_control = min(low_control, q)
need(viol2 == 0, "inequality (2) in 30000 configurations")
need(low >= 1 / (8 * np.pi), "Lemma 2: smallest (1-|P|)/A_L = %.4f, proved bound %.4f" % (low, 1 / (8 * np.pi)))
need(low_control < 1 / (8 * np.pi), "control: with the wrong left-out vector the quotient falls to %.2e" % low_control)

# --- Lemma 1 (both parts), exact enumeration of the 4^m sign patterns
r1 = r2 = 1e9
for t in range(600):
    n = int(rng.choice([3, 5, 7, 9, 11, 13])); m = (n - 1) // 2
    g = gaps(config(n, t % 6)); A = costs(g); i = A.index(min(A))
    h = np.array([g[(i + k) % n] for k in range(1, n + 1)]); al = np.cumsum(h)[:-1]
    ell2 = h[1:-1:2] ** 2; v = np.exp(1j * al); p = v[1::2] + v[0::2]
    S = np.zeros(1, complex); E = np.zeros(1); w = np.ones(1)
    for j in range(m):
        S = np.concatenate([S, S + p[j], S - p[j]]); E = np.concatenate([E + ell2[j], E, E])
        w = np.concatenate([w / 2, w / 4, w / 4])
    for X, Y in ((.5, .05), (.5, .5), (2, 2), (.01, .01), (1, .001)):
        f = np.clip(1 - np.abs(S.real) / X, 0, None) * np.clip(1 - np.abs(S.imag) / Y, 0, None)
        F = float((w * f).sum())
        r1 = min(r1, F * 36 * n / (X * Y))
        if A[i] > 1e-9:
            r2 = min(r2, float((w * f)[E >= A[i] / 8 - 1e-15].sum()) / F)
need(r1 >= 1, "Lemma 1: smallest F/(XY/36n) = %.3f" % r1)
need(r2 >= 3 / 8, "Lemma 1: smallest share of A_E >= A/8 = %.3f, proved 0.375" % r2)

# --- Lemma 3: share of the sign choices with |q+S_d|^2 <= 1 - A_E/40
r3 = 1.0
for t in range(4000):
    n = int(rng.choice([3, 5, 7, 9, 13, 17, 21])); m = (n - 1) // 2
    g = gaps(config(n, t % 6)); A = costs(g); i = A.index(min(A))
    h = np.array([g[(i + k) % n] for k in range(1, n + 1)]); al = np.cumsum(h)[:-1]
    v = np.exp(1j * al); d = v[1::2] - v[0::2]; ell2 = h[1:-1:2] ** 2
    E = rng.random(m) < rng.choice([.5, 1.1]); a = float(ell2[E].sum())
    if a < 1e-9:
        continue
    S = np.ones(1, complex)
    for z in d[E]:
        S = np.concatenate([S + z, S - z])
    r3 = min(r3, float(np.mean(np.abs(S) ** 2 <= 1 - a / 40)))
need(r3 > 0, "Lemma 3: smallest share of good signs %.4f (the proof gives a positive absolute constant)" % r3)

# --- the theorem itself: exact probabilities for small n
q, arg = 1e9, None
for t in range(6000):
    n = int(rng.choice(SIZES)); s = norms(np.exp(1j * config(n, t % 6)))
    for dl in 10 ** np.linspace(-6, 0, 13):
        x = n * float(np.mean(s <= 1 + dl + 1e-12)) / math.sqrt(dl)
        if x < q:
            q, arg = x, (n, t % 6, float(dl))
need(q > 0.5, "n P(|s| <= 1+delta)/sqrt(delta) >= %.3f in all samples (n, type, delta = %s)" % (q, arg))
s = norms([1, 1j])                                   # even n: the statement fails
need(np.mean(s <= 1.4) == 0, "control: for the even length n = 2 the probability at radius 1.4 is 0")

if bad:
    print("FAILED:", len(bad)); sys.exit(1)
print("check1: all tests passed")
