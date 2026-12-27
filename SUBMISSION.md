Subject: Erdős Problem #7 — PARTIAL — exact u(M) for odd M=1203..1601 (OEIS A399152 n=601..800)

Dear Erdős Problem a Day team,

I submit a finite partial result on Erdős Problem #7 (Erdős–Selfridge
odd covering systems; $25 prize for a verifiable resolution). The
problem remains open; this is not a complete solution and claims no
prize (all values are positive).

Result: exact u(M) for all 200 odd M with 1203<=M<=1601, with witnessing
residue choices, extending OEIS A399152 (n<=64), Bendkule's Dec 2026
table (n<=205), my table M=413..801 (VERIFIED, sbyabr) and my table
M=803..1201 published earlier on 27 Dec 2026. Spot values u(1215)=367,
u(1287)=506, u(1305)=426, u(1365)=370 (conditional, below), u(1395)=458
(conditional), u(1449)=542, u(1485)=363 (conditional), u(1575)=314;
smallest ratio u/M is 314/1575 at M=1575 (unconditional).

Package (code, data, logs, verification):
https://github.com/davidbp87-droid/erdos-7-odd-covering-u-1601

Method: elementary formulas for prime powers and pq; proved formula
u(pqr)=phi(M)-p-q-r+2; exact MILP (HiGHS, symmetry-broken) for 32
values, optimality solver-trusted with no dual certificate, including
M=1575 by a gauge encoding (CRT coordinate translations fix r_{p^a}=0;
the diagonal encoding reached incumbent 314 without proving optimality
in 900s, the gauge encoding proves it); M=1365 by Bendkule's 3qrs
formula (aiXiv:2612.03873, unrefereed, dual-MILP verified there) with
exhibited witness; M=1395 and M=1485 by Fang's formula
(aiXiv:2611.03542, unrefereed) with exhibited witnesses, MILP optimality
not proved in 900s — those three rows are conditional on the cited
lower bounds. The other 3^a*q*r rows were MILP-proved here and agree
with Fang's formula. Independent stdlib verifier checks all
witnesses/formulas and reproduces OEIS by brute force to M<=75; a
second gauge MILP encoding agrees on 9 hard rows. Negative control and
clean-copy test included. Novelty checked 27 Dec 2026 (OEIS incl.
b-file/Links searches, Zenodo/DataCite, EPAD Dec-2026): no consecutive
u(M) table beyond M=1201 located; dated negative search, not priority
proof. Superseded: issue #797 had listed M<=9007; novelty withdrawn.

Outcome class: PARTIAL (finite table).
Consent to publish this submission and the package: yes.

Disclosure: this work was prepared with AI assistance (Muse (Meta)
Spark 1.3) at my direction. I authorised the work and this submission
but did not personally check the mathematics. It has not been peer
reviewed.

David Balsa <davidbp87@gmail.com>

---
Correction (27 Dec 2026): see README correction section. Novelty
withdrawn (teorth/erdosproblems issue #797, 24 Dec 2026, listed every
odd M <= 9007); values cross-checked against it with
check_issue797.py, 0 mismatches. Signed David Balsa
<davidbp87@gmail.com>, consent to publish yes, AI disclosure Muse
(Meta) Spark 1.3, David authorised and did not personally check the
mathematics, no peer review.
