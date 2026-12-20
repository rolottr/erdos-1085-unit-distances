# Two partitions for unit distances in three dimensions 

**Status:** Preprint (`u_3(n) <= C_eps n^{103/69+eps}`), awaiting independent human expert review.

**Author:** Nicolas Fernando Martini (nmartini.dev@gmail.com).

## What this is

A LaTeX manuscript proving that for every $\varepsilon>0$ and all $n$-point sets $P,Q\subset\mathbb R^3$,

$$\#\{(p,q)\in P\times Q:\ |p-q|=1\}\ \le\ C_\varepsilon\, n^{103/69+\varepsilon},$$

so $u_3(n)\le C_\varepsilon n^{103/69+\varepsilon}$. This improves Zahl's bound $O_\varepsilon(n^{295/197+\varepsilon})$
(arXiv:1706.05118v3 / IMRN 2019) by $64/13593$ in the exponent. The conjectured exponent $4/3$, in the sense
$u_3(n)\ll_\varepsilon n^{4/3+\varepsilon}$, remains open (Erdős's lower bound is $\Omega(n^{4/3}\log\log n)$).

The proof partitions the points at two scales in $\mathbb R^3$ ($H=n^{13/69}$, then $D/H=n^{4/69}$ inside each
coarse part) and pools the circles $S_p\cap S_{p'}$ from each coarse part separately. Because both defining
spheres are centred in one coarse part, Bézout's theorem bounds the number of pooled circles on *every*
algebraic surface of degree $\le L$ by $L|P_i|$ (for $L=400$ and for one further constant $L_\varepsilon\ge400$). This is
exactly the degeneracy hypothesis of a cutting lemma for such pools and of an incidence bound for points and
pseudo-segments on circles; both are proved in the manuscript for circles (Lemma 2.4 and Appendix A), so that the proof
does not rely on the corresponding proofs in Zahl's paper and never uses its Section 5 (the dual-space partition).

## Files

| File | Contents |
|---|---|
| `main.tex` | The manuscript (`amsart`; introduction and main theorem; preliminaries quoted from Zahl with his numbering; Lemma 2.4 with its five-step proof, equations (2) and (3); the two-scale partition; remarks on optimality of the exponent and the gap to $4/3$; Appendix A, the cutting lemma for pools of circles). |
| `verify_exponents.py` | Exact rational checker: the seven printed exponents (each tested individually), the optimality certificate, the one-scale specialization $h=b$, the geometric series of Lemma 3.1, the Guth–Zahl degree check used in Lemma 2.4, aggregation inequalities, small exact configurations. Standard library only, runs in well under a second. |
| `EXPERT_CHECK_SUMMARY.md` | Verification guide for an expert discrete geometer: which step uses which numbered statement, the delicate points of the proof and how the text handles them, where to attack first, limits of the verification. |

## Compiling

```
pdflatex main.tex
pdflatex main.tex      # second pass for cross-references
```

Standard packages only (`amsmath`, `amssymb`, `amsthm`, `hyperref`); no bibliography tool is needed
(`thebibliography` is inline). The current source compiles cleanly with Tectonic 0.17.0 (XeTeX-based
engine; no separate pdfLaTeX log was inspected locally): 44 pages, no errors, no undefined references or citations, no hyperref warnings, no overfull or
underfull boxes. `\cO` is defined, the mathematical section titles use `\texorpdfstring`, `\raggedbottom` lets
pages end short, and the PDF author metadata is set. Please compile locally once and read the log before circulating.

## Running the checks

```
python3 -B verify_exponents.py --self-test    # confirms three planted exponent errors are detected
python3 -B verify_exponents.py                # all checks
```

Expected output of the second command (exit code 0):

```
exponents ['103/69', '87/69', '103/69', '307/207', '95/69', '103/69', '102/69']
LP certificate 13*E1 + 8*E3 + 2*E6 = 103/3 verified; one scale (h = b) = 3/2 at b = 1/4 only
geometric series identity of Lemma 3.1 (eta = 2, R = q^2) verified; no factor k
Guth-Zahl Proposition 3.5 check for t = 2: deg Q <= 300 <= 400
128 subsets, 125 centers, 625 load tuples, finite checks complete
```

## Honest status

- The argument has not been checked by a human expert.
- The finite checks certify arithmetic only; they say nothing about the partitioning or incidence theorems.
- Four points deserve a human eye first (see `EXPERT_CHECK_SUMMARY.md`): Lemma 2.4, Steps 2–5 (the greedy peeling, the wall
  handled over all irreducible factors of the partitioning polynomial, and the recursion whose recursive terms carry the coefficient
  $1$), the guarantee in the proof of the cutting lemma (Appendix A), the multi-level partition lemma with its per-sphere count,
  and the containment bound $L|P_i|$ for arbitrary surfaces of degree $\le L$.
- The external results the proof quotes (Guth, Guth–Zahl, Sharir–Zahl, and Zahl's Theorems 2.1–2.3 and Lemma 2.2) are not
  reproved. Bibliographic data for Zahl's paper and the erratum (IMRN volume, issue, pages, DOIs) follow the publisher's records
  (Crossref); the history statements follow the sources cited in the manuscript and should be confirmed once more by the author
  before submission.
