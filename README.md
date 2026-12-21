# Two partitions for unit distances in three dimensions 

**Correction, 21 December 2026.** The exponent $103/69$ is not new here. Peiwei Wu and Qian Peng, *Unit distances and rich spheres in three dimensions* ([Zenodo, 10 December 2026](https://doi.org/10.5281/zenodo.25048834), [code release v1.0.0](https://github.com/zxcipo753/erdos-3d-unit-distances-103-69/releases/tag/v1.0.0)), posted a proof of $u_3(n)=O_\varepsilon(n^{103/69+\varepsilon})$ ten days before version 0.1.0 of this repository (20 December 2026), which did not cite it. `main.tex` now cites Wu and Peng, claims no priority for the exponent or for the two-scale partition of the centers, and compares the two proofs (Section 1.4 of the manuscript). The proof itself is unchanged. Details: [Relationship to Wu and Peng](#relationship-to-wu-and-peng).

**Status:** Preprint claiming $u_3(n) \le C_\varepsilon n^{103/69+\varepsilon}$. **Not verified.** No human expert has checked the proof, there is no machine proof, and the only outside review so far is AI-assisted and did not check the geometry ([Verification scope](#verification-scope)). Read the bound as claimed, not as established.

**Author:** Nicolas Fernando Martini (nmartini.dev@gmail.com).

## What this is

A LaTeX manuscript with a proof that for every $\varepsilon>0$ and all $n$-point sets $P,Q\subset\mathbb R^3$,

$$\#\{(p,q)\in P\times Q:\ |p-q|=1\}\ \le\ C_\varepsilon\, n^{103/69+\varepsilon},$$

so $u_3(n)\le C_\varepsilon n^{103/69+\varepsilon}$. This is below Zahl's bound $O_\varepsilon(n^{295/197+\varepsilon})$
(arXiv:1706.05118v3 / IMRN 2019) by $64/13593$ in the exponent; the same exponent was first posted by Wu and Peng
on 10 December 2026 (see the correction above). The conjectured exponent $4/3$, in the sense
$u_3(n)\ll_\varepsilon n^{4/3+\varepsilon}$, remains open (Erdős's lower bound is $\Omega(n^{4/3}\log\log n)$).

The proof partitions the points at two scales in $\mathbb R^3$ ($H=n^{13/69}$, then $D/H=n^{4/69}$ inside each
coarse part) and pools the circles $S_p\cap S_{p'}$ from each coarse part separately. Because both defining
spheres are centred in one coarse part, Bézout's theorem bounds the number of pooled circles on *every*
algebraic surface of degree $\le L$ by $L|P_i|$ (for $L=400$ and for one further constant $L_\varepsilon\ge400$). This is
exactly the degeneracy hypothesis of a cutting lemma for such pools and of an incidence bound for points and
pseudo-segments on circles; both are proved in the manuscript for circles (Lemma 2.4 and Appendix A), so that the proof
does not rely on the corresponding proofs in Zahl's paper and never uses its Section 5 (the dual-space partition).

## Relationship to Wu and Peng

Wu and Peng's preprint (Theorem A) states $u_3(n)=O_\varepsilon(n^{103/69+\varepsilon})$, the same exponent as here. Section 1.2 and Section 1.4 of `main.tex` give the comparison; in short:

- **Shared.** Both proofs partition the set of centers at the scales $n^{13/69}$ and $n^{17/69}$ and keep the circles $S_p\cap S_{p'}$ arising from the centers of one coarse block together. The number of coarse blocks ($n^{39/69}$), the centers per block ($n^{30/69}$), the circles per block ($n^{48/69}$) and the cost of the visits to fine cells ($nD^2$) are counted alike. This repository claims no priority for the exponent or for this two-scale arrangement.
- **Different afterwards.** Wu and Peng remove the circles lying on degree-$\le 400$ surfaces that carry more than $L_0^{2/3}$ circles, count the queries on those surfaces by their Lemma 2.1, cut the remaining circles with Zahl's Corollary 3.2, and then partition the *query* set in a tree with a third scale $T=n^{16/69}$. Here no circle is removed: Bézout's theorem gives the containment bound $L|P_i|$ on every surface of degree $\le L$ (Lemma 3.4), and a cutting lemma and a point–circle incidence bound, both proved in the manuscript for circles (Lemma 2.4 and Appendix A), are applied to each pool as a whole; the query set is never partitioned and there is no third scale.
- **Different partition lemma.** Wu and Peng move the centers to generic positions and use thin shells, which avoids points on partitioning surfaces, and treat blocks of at most two centers separately. Lemma 3.1 here keeps the points in place and partitions on the partitioning surfaces, with constants uniform in the numbers of points and spheres.
- **Different statements.** Theorem 1.1 here is bipartite ($P$, $Q$); Theorem A of Wu and Peng is stated for $u_3(n)$. Their preprint also proves bounds for $k$-rich spheres (Theorems B and C), which have no counterpart here. The optimality certificates belong to the respective schemes (here $13E_1+8E_3+2E_6=103/3$ for the seven terms of Table 1).

The first version of this manuscript (20 December 2026) did not cite Wu and Peng: the prior-work search made that day did not find their deposit, which the author learned of on 21 December 2026. We have read Wu and Peng's paper to write the comparison above; we have not checked their proof and make no correctness judgement about it.

## Verification scope

- **Checked mechanically:** the exponent arithmetic only. `verify_exponents.py` (exact rational arithmetic) confirms the seven exponents of Table 1, the optimality certificate, and small finite identities. It certifies nothing about the partitioning or incidence arguments.
- **AI-assisted referee passes (internal):** the manuscript went through several rounds of adversarial review by three model families (OpenAI Codex, Google Gemini, Zhipu GLM 5.4), run inside the author's own pipeline. The first rounds found errors in the written proofs (the incidence bound of Lemma 2.4, the lemma on two unit spheres through a curve, the cutting lemma of Appendix A) and in a history statement; later rounds asked for local repairs of constants, hypotheses and wording, which were applied. No round reported a counterexample to the theorem. The last written verdicts of Codex and Gemini on the near-final text were "patch required" for small constant and wording repairs, and no clean written sign-off on the final text is archived. These passes are not independent reviews and none is a human review; the reports are not published.
- **Outside review:** one AI-assisted review by a fourth family ([erdosproblemaday.com submission 2bxc3a](https://erdosproblemaday.com/submission/2bxc3a), 21 December 2026) reran the exponent checker and the LaTeX build, recorded that the exponent had been posted earlier by Wu and Peng, and returned the verdict **UNVERIFIED**: its referee states that it could not check the geometry. That review is what led to the correction above.
- **Not checked:** the geometric arguments (Lemma 2.4, Appendix A, Lemma 3.1 and the quoted theorems) have not been checked by a human expert or by any outside reviewer, and there is no machine proof.

## Files

| File | Contents |
|---|---|
| `main.tex` | The manuscript (`amsart`; introduction and main theorem; the note on Wu and Peng in Section 1.2 and the comparison of the two proofs in Section 1.4, both added 21 December 2026; preliminaries quoted from Zahl with his numbering; Lemma 2.4 with its five-step proof, equations (2) and (3); the two-scale partition; remarks on optimality of the exponent and the gap to $4/3$; Appendix A, the cutting lemma for pools of circles). |
| `verify_exponents.py` | Exact rational checker: the seven printed exponents (each tested individually), the optimality certificate, the one-scale specialization $h=b$, the geometric series of Lemma 3.1, the Guth–Zahl degree check used in Lemma 2.4, aggregation inequalities, small exact configurations. Standard library only, runs in well under a second. |
| `EXPERT_CHECK_SUMMARY.md` | Verification guide for an expert discrete geometer: which step uses which numbered statement, the delicate points of the proof and how the text handles them, where to attack first, limits of the verification. |

## Compiling

```
pdflatex main.tex
pdflatex main.tex      # second pass for cross-references
```

Standard packages only (`amsmath`, `amssymb`, `amsthm`, `hyperref`); no bibliography tool is needed
(`thebibliography` is inline). The current source compiles cleanly with Tectonic 0.17.0 (XeTeX-based
engine; no separate pdfLaTeX log was inspected locally): 46 pages, no errors, no undefined references or citations, no hyperref warnings, no overfull or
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
- The exponent $103/69$ and the two-scale partition of the centers were posted earlier by Wu and Peng (Zenodo, 10 December 2026). This manuscript is a second proof with a different counting step; it claims no priority for the exponent, and the proof of Wu and Peng has not been checked here.
- The finite checks certify arithmetic only; they say nothing about the partitioning or incidence theorems.
- Four points deserve a human eye first (see `EXPERT_CHECK_SUMMARY.md`): Lemma 2.4, Steps 2–5 (the greedy peeling, the wall
  handled over all irreducible factors of the partitioning polynomial, and the recursion whose recursive terms carry the coefficient
  $1$), the guarantee in the proof of the cutting lemma (Appendix A), the multi-level partition lemma with its per-sphere count,
  and the containment bound $L|P_i|$ for arbitrary surfaces of degree $\le L$.
- The external results the proof quotes (Guth, Guth–Zahl, Sharir–Zahl, and Zahl's Theorems 2.1–2.3 and Lemma 2.2) are not
  reproved. Bibliographic data for Zahl's paper and the erratum (IMRN volume, issue, pages, DOIs) follow the publisher's records
  (Crossref); the history statements follow the sources cited in the manuscript and should be confirmed once more by the author
  before submission.
