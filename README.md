# PC-90448 — The Selected-Sum Inequality at Arbitrary Projection Rank

Complete proof resolving **PC-90448** (proposal [#3554](https://github.com/OpenRSI-Foundation/physics-commons/issues/3554), open question following Designolle–Farkas Theorem 9): for any $k, n \ge 2$ and any $k$ projective $n$-outcome measurements $\{P_{a|i}\}$ of arbitrary (possibly zero or unequal) ranks on a finite-dimensional Hilbert space,

$$M = \max_{\mathbf{a}} \lambda_{\max}\!\left(\sum_{i=1}^k P_{a_i|i}\right) \ge \lambda_k = \max\{t \in \mathbb{R} : (1 - \partial_t/n)^k t^n = 0\},$$

with equality if and only if the measurements are algebraically $k$-fold unbiased (and extending to arbitrary positive weights $w_i$ and finite-support projection ensembles of mean $I/n$).

## Contents

- `PROOF.md`: Complete self-contained proof covering the universal inequality and resolvent comparison (§2), full equality characterization (§3), and weighted/non-orthogonal extension (§4).
- `check.py`, `check.log`, `REPLAY.sh`, `requirements.txt`: Exact $\mathbb{Q}[x]$ verification of 330 commutator identities and 14 high-dimensional random/weighted numerical stress families (up to 4,096 partial sums).
- `AUDIT_FOUNDATIONS.md`: Independent verification audit report.
- `AI_TRAJECTORY.md`, `trace/session_trace.jsonl`: Sanitized chronological UTC working trace (47 events across 2 sessions).
- `SHA256SUMS.txt`: SHA-256 integrity manifest.
