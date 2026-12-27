# Erdős Problem #7 — exact u(M) for odd M = 1203,…,1601 (OEIS A399152, n = 601,…,800)

## Problem

Erdős Problem #7, the Erdős–Selfridge question: does there exist a covering
system with distinct odd moduli? For odd M, let u(M) be the minimum, over
choices of one residue class r_d mod d for each divisor d > 1 of M, of the
number of residues mod M covered by none of the classes (OEIS A399152:
a(n) = u(2n+1)). An odd covering system with moduli dividing M exists iff
u(M) = 0. The problem is open; a $25 prize is listed for a verifiable
resolution. This package is a **finite partial result** and claims no prize:
every u(M) below is positive.


## Correction (27 Dec 2026, reviewer verdicts q711e3 / sbyabr)

**Novelty withdrawn.** This range is not new either: the reviewer
pointed out that teorth/erdosproblems issue #797 (24 Dec 2026) had
already listed u(M) for every odd M ≤ 9007, which covers
1203 ≤ M ≤ 1601, and asked that that repository's issues be checked
before extending the table further. We have now checked: on
27 Dec 2026 `check_issue797.py` reconstructed the issue's values
from its search-free bound T(M) plus its 398 listed exceptions and
matched every row of `u_values.csv` (see `check_issue797.log`),
including the three conditional rows u(1365) = 370, u(1395) = 458,
u(1485) = 363, which appear in the issue's exception list. That list
rests on unreviewed exhaustive branch and bound there, so those
three rows stay conditional as stated below; agreement is a
cross-check, not a proof. This package is an independent
recomputation with witnesses, not an extension of the known table,
and the table will not be extended further without checking that
repository's issues first.

## Result (27 Dec 2026)

`u_values.csv` gives u(M) for all 200 odd M with 1203 ≤ M ≤ 1601
(n = 601,…,800 in A399152), with a witnessing choice of residues for each M
in `witnesses.jsonl`. Originally presented as extending the earlier
tables; see the correction above: issue #797 already listed this
range, so this is an independent recomputation.
Spot values: u(1215) = 367, u(1287) = 506, u(1305) = 426, u(1365) = 370
(conditional, below), u(1395) = 458 (conditional), u(1449) = 542,
u(1485) = 363 (conditional), u(1575) = 314. The smallest ratio u(M)/M in
the range is 314/1575 ≈ 0.1994 at M = 1575 (unconditional, MILP-proved);
the next smallest are the conditional rows 363/1485 and 370/1365.

## Method, by factorisation type

Counts: 78 values M = pq, 57 prime powers, 30 values M = pqr, 32 values
by MILP, 1 value M = 1365 = 3·5·7·13 by Bendkule's formula, 2 values
(M = 1395 = 3²·5·31, M = 1485 = 3³·5·11) conditional on Fang's formula.

- **Prime power p^a:** u = p^a − (p^a−1)/(p−1) (classes mod p,…,p^a can be
  chosen pairwise disjoint and no choice covers more).
- **M = pq, distinct primes:** u = φ(M) − 1.
- **M = pqr, distinct primes p<q<r:** u = φ(M) − p − q − r + 2. Proof:
  translate so the prime classes are 0 mod p, q, r (CRT); they then cover
  exactly the non-units, and the classes mod pq, pr, qr, M cover at most
  r−1, q−1, p−1, 1 units. The exhibited construction attains the bound
  (unit sets separated by residues 1 vs 2 mod p, q, r).
- **M = 1365 = 3qrs (5,7,13):** Bendkule's formula (aiXiv:2612.03873,
  Dec 2026, not peer reviewed) u = 2qrs − 3(qr+qs+rs) + 2q + r + s + 3
  = 370, with an exhibited annealing witness. Bendkule dual-verified this
  value by SCIP and HiGHS MILP there; our own gauge MILP did not prove
  optimality within 600 s. Exactness rests on that formula's lower bound.
- **M = 1395, 1485 (3^a·q·r):** Fang's formula (aiXiv:2611.03542,
  Nov 2026, not peer reviewed) gives 458 and 363; annealing witnesses
  attain them; our MILP did not prove optimality in 900 s for either.
  Exactness is conditional on Fang's lower bound. The other 3^a·q·r rows
  in range (1287, 1305, 1449) were proved optimal by MILP here and agree
  with Fang's formula, an independent cross-check.
- **Remaining 32 values:** exact MILP (HiGHS via scipy), minimising
  uncovered residues over divisors d < M (then u = optimum − 1), with
  translation symmetry (r_{d_0} = 0) and unit-scaling symmetry
  (r_p ∈ {0,1} for prime divisors p ≠ d_0). **Optimality is
  solver-trusted**: no dual/DRAT certificate is exported.
  M = 1575 = 3²·5²·7 is proved instead by a second, gauge encoding:
  via CRT, translating each prime-power coordinate independently sends
  chosen classes to chosen classes, so r_{p^a} = 0 may be fixed for every
  p^a ∥ M, and unit scaling then gives r_p ∈ {0,1} for a > 1. The
  diagonal encoding reached incumbent 314 without proving optimality in
  900 s; the gauge encoding proves u(1575) = 314 (see `solve.log`,
  `verify_gauge.log`).

## Verification (adversarial)

- `verify7.py` (stdlib only): brute-force DFS recomputes u(M) for odd
  M ≤ 75 and matches OEIS A399152; checks completeness of the range,
  recomputes uncovered residues from every witness, checks all formula
  rows (including Fang's formula as a cross-check on the MILP-proved
  3^a·q·r rows), u(M) > 0 throughout, and rejects a perturbed value
  (negative control). See `verify.log`.
- `verify_gauge.py`: second, independently structured MILP encoding
  (gauge symmetry above) re-solves 9 hard rows
  (1215, 1225, 1275, 1323, 1425, 1521, 1573, 1575, 1593) and agrees with
  the table on all of them. See `verify_gauge.log`. (The gauge encoding
  did not prove M = 1365 within 600 s; that row stays conditional.)
- Clean-copy test: `verify7.py` run from a fresh copy of the package
  passes (see `clean_copy.log`).
- `check_issue797.py` (added 27 Dec 2026): reconstructs issue #797's
  values (bound T(M) + 398 exceptions) and matches all 200 rows;
  negative control included. See `check_issue797.log`.
- Trust assumptions: MILP optimality for the 32 MILP rows (HiGHS, no
  certificate); Bendkule's lower bound for M = 1365; Fang's lower bound
  for M = 1395, 1485. Everything else is proved or brute-force checked.

## Novelty check (27 Dec 2026, before computing)

EPAD board/submissions for #7 (own tables to M = 801 VERIFIED 25 Dec and
803,…,1201 published 27 Dec; no consecutive u(M) table beyond 1201
located), OEIS A399152 (64 terms on the page; Bendkule to M = 411 plus
isolated dual-verified values including M = 1365; no b-file/Links terms
beyond 1201 found in searches), Zenodo/DataCite December 2026 #7 deposits
(min-modulus / distortion results, no consecutive u(M) tables), aiXiv
Bendkule/Fang as cited. Dated negative search, not a proof of
priority. **Superseded 27 Dec 2026:** the search missed
teorth/erdosproblems issue #797 (24 Dec 2026), which listed every
odd M ≤ 9007; novelty is withdrawn (see correction above).

## Caveats

- Finite table only; the Erdős–Selfridge question remains open.
- 32 rows solver-trusted (HiGHS optimality, no certificate);
  M = 1365 conditional on Bendkule's unrefereed formula;
  M = 1395, 1485 conditional on Fang's unrefereed formula.

## Reproduce

```
python3 solve7.py 1203 1601   # needs scipy; checkpoints; hours (900s caps)
python3 verify7.py            # stdlib only
python3 check_issue797.py     # cross-check vs issue #797, stdlib only
python3 verify_gauge.py 1215 1225 1275 1323 1425 1521 1573 1575 1593
```

## Disclosure

Prepared with AI assistance (Muse (Meta) Spark 1.3) at the direction of
David Balsa, who authorised the work and the submission but did not
personally check the mathematics. No peer review.

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
