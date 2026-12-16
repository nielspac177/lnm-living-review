"""Numerical checks for the "The math" section of the page (index.html, id="math").

Run: python3 scripts/math_checks.py   (needs numpy and scipy)
Synthetic data only. Each line prints PASS or FAIL and the number it tested.
R1..R6 match the numbered results on the page.
"""
import numpy as np
from scipy import stats

rng = np.random.default_rng(7)
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name, extra)


# R1. One subject: the seed map is linear in the mask (weights = SD), up to one scalar.
T, n = 400, 60
X = rng.standard_normal((T, n)) @ rng.standard_normal((n, n)) * rng.uniform(0.5, 2, n)
L = rng.choice(n, 7, replace=False)
seed = X[:, L].mean(1)
direct = np.array([np.corrcoef(seed, X[:, v])[0, 1] for v in range(n)])
R = np.corrcoef(X.T)
sd = X.std(0, ddof=1)
formula = (sd[L] @ R[L, :]) / (len(L) * seed.std(ddof=1))
check("R1 r(L,v) = sum_i sd_i r(i,v) / (m sd_L)", np.allclose(direct, formula),
      f"max error {abs(direct - formula).max():.1e}")

# Low-rank normative connectome used below: 4 shared modes plus noise, 40 subjects.
n, k = 200, 4
U = np.linalg.qr(rng.standard_normal((n, k)))[0]
U[:, 0] = np.abs(U[:, 0])
amp = np.array([6.0, 3.0, 2.0, 1.5])


def subject():
    Z = (rng.standard_normal((T, k)) * amp) @ U.T * 10 + rng.standard_normal((T, n))
    return np.corrcoef(Z.T)


Cs = [subject() for _ in range(40)]
Cbar = np.mean(Cs, 0)
np.fill_diagonal(Cbar, 0)
strength = Cbar.sum(0)
evals, evecs = np.linalg.eigh(Cbar)
pc1 = evecs[:, -1] * np.sign(evecs[:, -1].sum())

# R2. Group pipeline (per-subject seed map, Fisher z, one-sample t) vs l^T Cbar.
lesion = np.zeros(n)
lesion[rng.choice(n, 10, replace=False)] = 1
idx = lesion.astype(bool)
zs = []
for C in Cs:  # unit-variance series, so the seed map is (l^T C) / sqrt(l^T C l)
    zs.append(np.arctanh(np.clip(C[idx].sum(0) / np.sqrt(C[np.ix_(idx, idx)].sum()), -0.999, 0.999)))
zs = np.array(zs)
tmap = zs.mean(0) / (zs.std(0, ddof=1) / np.sqrt(len(zs)))
r2 = np.corrcoef(tmap[~idx], (lesion @ Cbar)[~idx])[0, 1]
check("R2 full t-map vs l^T C, spatial r outside the lesion", r2 > 0.9, f"r = {r2:.3f}")

# R3. Many scattered lesions: the average map tends to strength (1^T C) and PC1.
maps = []
for _ in range(300):
    l = np.zeros(n)
    l[rng.choice(n, rng.integers(3, 30), replace=False)] = 1
    maps.append(l @ Cbar / l.sum())
avg = np.mean(maps, 0)
check("R3 identity 1^T C = strength", np.allclose(np.ones(n) @ Cbar, strength))
check("R3 average of 300 lesion maps vs strength", np.corrcoef(avg, strength)[0, 1] > 0.95,
      f"r = {np.corrcoef(avg, strength)[0, 1]:.3f}")
check("R3 average of 300 lesion maps vs PC1", np.corrcoef(avg, pc1)[0, 1] > 0.95,
      f"r = {np.corrcoef(avg, pc1)[0, 1]:.3f}")
single = np.median([np.corrcoef(mp, pc1)[0, 1] for mp in maps[:50]])
check("R3 single small-lesion maps already lean on PC1", single > 0.3, f"median r = {single:.2f}")
Cpos = np.abs(Cbar)  # a matrix that meets Perron's condition (all entries >= 0)
v1 = np.linalg.eigh(Cpos)[1][:, -1]
check("R3 Perron: if C >= 0 entrywise, PC1 is one-signed", (v1 > 0).all() or (v1 < 0).all())
print("     note: this synthetic Cbar has", f"{(Cbar < 0).mean():.0%}", "negative entries, so Perron does not apply to it;",
      f"its PC1 is still {(pc1 > 0).mean():.0%} positive")


# R4. Case-control contrast: matched lesion volume cancels most of the shared part.
def density(nles, size, hot=None):
    W = np.zeros(n)
    for _ in range(nles):
        l = np.zeros(n)
        l[rng.choice(n, size, replace=False)] = 1
        if hot is not None:
            l[hot] = 1
        W += l
    return W / nles


hot = np.arange(5)
controls = density(400, 15)
cases_matched = density(400, 15, hot)   # same random load as controls, plus regions 0-4
cases_small = density(400, 5, hot)      # cases' lesions are smaller overall, plus regions 0-4
r_m = abs(np.corrcoef((cases_matched - controls) @ Cbar, strength)[0, 1])
r_s = abs(np.corrcoef((cases_small - controls) @ Cbar, strength)[0, 1])
check("R4 volume-mismatched contrast is more strength-like than a matched one", r_s > r_m,
      f"|r| with strength: mismatched {r_s:.2f}, matched {r_m:.2f}")

# R5. The null C - mean(C) removes one direction; the top-3 PC structure stays.
Cn = Cbar - Cbar.mean(0, keepdims=True)
l = np.zeros(n)
l[rng.choice(n, 12, replace=False)] = 1
check("R5 identity l^T (C - 1 cbar^T) = l^T C - m cbar",
      np.allclose(l @ Cn, l @ Cbar - l.sum() * Cbar.mean(0)))
cbar = Cbar.mean(0)
resid = lambda v: v - (v @ cbar) / (cbar @ cbar) * cbar   # part of a map orthogonal to the mean map
check("R5 the null changes a map only along the mean map; everything orthogonal to it is untouched",
      np.allclose(resid(l @ Cn), resid(l @ Cbar)))
c23 = [abs(np.corrcoef(l @ Cn, evecs[:, -j])[0, 1]) for j in (2, 3)]
print(f"     after the null, |r| of the map with PC2 and PC3: {c23[0]:.2f}, {c23[1]:.2f}")


# R5b. rLNM (Libedinsky): M'_a = (2M_a - M_b - M_c)/3 leaves (2a_a - a_b - a_c)/3 of a shared map.
sh, da_, db_, dc_ = rng.standard_normal((4, n))
al = np.array([1.0, 1.4, 0.7])  # shared-map weights that differ between disorders
Ma, Mb, Mc = al[0] * sh + da_, al[1] * sh + db_, al[2] * sh + dc_
lhs = (2 * Ma - Mb - Mc) / 3
check("R5b rLNM equals the map minus the mean of the three", np.allclose(lhs, Ma - (Ma + Mb + Mc) / 3))
check("R5b residual shared weight is (2a_a - a_b - a_c)/3",
      np.allclose(lhs, (2 * al[0] - al[1] - al[2]) / 3 * sh + (2 * da_ - db_ - dc_) / 3))


# R6. Significance of one correlation depends on the number of connectome subjects.
def p_of(r, S):
    t = r * np.sqrt((S - 2) / (1 - r * r))
    return 2 * stats.t.sf(abs(t), S - 2)


check("R6 r = 0.08 with 2000 subjects: p < 0.0005", p_of(0.08, 2000) < 0.0005, f"p = {p_of(0.08, 2000):.5f}")
check("R6 r = 0.30 with 40 subjects: p > 0.05", p_of(0.30, 40) > 0.05, f"p = {p_of(0.30, 40):.3f}")

print(f"{sum(results)} of {len(results)} checks passed")
raise SystemExit(0 if all(results) else 1)
