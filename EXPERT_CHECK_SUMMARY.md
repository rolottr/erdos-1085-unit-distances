# Expert verification summary

**Manuscript:** *Two partitions for unit distances in three dimensions* (`main.tex`, v0.1.0 preprint).
**Author:** Nicolas Fernando Martini (nmartini.dev@gmail.com).
**Claim.** For every $\varepsilon>0$ and all $P,Q\subset\mathbb R^3$ with $|P|=|Q|=n$,
$\#\{(p,q)\in P\times Q:|p-q|=1\}\le C_\varepsilon n^{103/69+\varepsilon}$; hence $u_3(n)\le C_\varepsilon n^{103/69+\varepsilon}$.
$103/69=1.49275\ldots$, $295/197=1.49746\ldots$, difference $64/13593$. The exponent $103/69$ was first posted by Wu and Peng (Zenodo, 10 December 2026): their proof also partitions the centers at the scales $n^{13/69}$ and $n^{17/69}$ and pools the circles block by block, and differs afterwards (`main.tex` Sections 1.2 and 1.4, added 21 December 2026). No priority is claimed for the exponent. The conjectured exponent $4/3$, in the sense
$u_3(n)\ll_\varepsilon n^{4/3+\varepsilon}$, is not reached; Erdős's lower bound $u_3(n)=\Omega(n^{4/3}\log\log n)$ rules out $O(n^{4/3})$.

**Status.** Preprint awaiting human expert review. The arithmetic of the exponent optimization, the optimality certificate and several finite configurations
are checked mechanically by `verify_exponents.py`. The geometric arguments are not machine-checked, and no human expert has
verified the proof.

**Reference.** J. Zahl, *Breaking the 3/2 barrier for unit distances in three dimensions*, arXiv:1706.05118**v3**
(28 Feb 2022) = IMRN 2019, no. 20, 6235–6284, with the erratum (IMRN 2023, no. 2, 1795–1800) incorporated. All numbers
below are those of v3.

## 1. Where each step of the proof touches the literature

| Step in `main.tex` | Statement used | Where in [Z] | Check |
|---|---|---|---|
| §2.2 quoted Theorems 2.1, 2.2, 2.3 and Lemma 2.1 of Zahl | adapted to the notation and conventions of the manuscript | Thm 2.1 l.159–161; Lem 2.1 l.165–168; Thm 2.2 l.171–173; Thm 2.3 l.177–179 | hypotheses and conclusions as in [Z]; in Thm 2.2 the cells are the connected components of $Z(P)\setminus Z(Q)$ (Zahl 2015 Thm 2.3); each component lies in one strict-sign realization of $Q$ but is not identified with it (Zahl 2013 Thm 11 and the example following it); singular points are not discarded |
| §2.3 quoted Lemma 3.2, Corollary 3.2 of Zahl | adapted; "variety" read as *proper* variety, the cap being a hypothesis on the supplied $B$ | Lem 3.2 l.491–493; Cor 3.2 l.508–514 | comparison only; neither proof is used (Remark 2.3) |
| §2.4 quoted Lemma 4.1 of Zahl | adapted | Lem 4.1 l.574–580 | comparison only; neither its proof nor the auxiliary Lemma 4.2 of [Z] is used (the proof of Lemma 4.1 in [Z] is incomplete for $m>n^{3/2}$) |
| Lemma 2.4 (point–circle bounds (2), (3)) | Guth–Zahl Thm 1.2 (over $\mathbb C$); Zahl Lemma 2.2 (contrapositive, $t=2$), through Guth–Zahl Lem 8.13, Prop 10.2, Cor 12.1, Thm 8.1 and Prop 3.5 | Lem 2.2 l.188–201 | five-step proof valid for all $m,u$: planar drawing bound (6); greedy peeling (7) with the recursive term at coefficient $1$; one partition (9); the wall handled with all factors simultaneously (10)–(11); recursion (13)–(15) with explicit termination |
| Lemma A.4 (cutting lemma for pools) | Guth Thm 0.3; Sharir–Zahl Thm 1.1; the complex lift bound (degree $\le4$) is proved directly in Lemma A.1 (Sharir–Zahl Lem 2.5 proves the real form) | — | constant degree $L_\eta\ge400$; replaces the depth-cycle proof of Zahl §3; the guarantee (iv) carries the hypothesis that $\pi$ is injective on $\tilde C_1\cup\tilde C_2$ |
| Lemmas 2.6–2.8 (Bézout; real-ideal cover; two unit spheres per curve) | none; Lem 2.7 is a derivation of Lem 2.1 of Zahl | l.165–168 | constant $g$ and $\Gamma\not\subset\{W=0\}$ handled; Lem 2.6(b) is argued on the normalization of the curve |
| **Lemma 3.1 (partition with incidence error)** | Thm 2.1 at each node; Thm 2.3 for sphere–cell visits; Thm 2.2 on each boundary surface | as above | per-sphere count separated from the total point charge $3M$; error term $O_\eta(M+sT^{2+\eta})$; $A_\eta$ depends on $R$, hence on $\eta$ only |
| Lemma 3.2 (two scales), 3.3–3.4 (pooling, containment $L|P_i|$ for every $L$), Remark 3.5 (degree convention for proper varieties), 3.6 (charging) | none beyond Lemma 3.1 and Bézout | — | constants $A_f,A_c$ of the two scales distinguished, $A=A_fA_c$; block-size parameter $L_{\rm part}$ distinct from the degree $L$ |
| Theorem 1.1 (summation, Table 1) | Lemma 2.4, Lemma A.4 | — | run `verify_exponents.py` |
| Proposition 4.1 (optimality of $103/69$) | none | — | identity $13E_1+8E_3+2E_6=103/3$, on $0\le h\le b\le1/3$ |

Section 5 of Zahl (Lemma 5.1, dual-space partition, cases (A)/(B)/(C)) and Theorems 2.4, 2.5 of Zahl
(Aronov–Koltun–Sharir, Apfelbaum–Sharir) are **not** used anywhere. Nor are the proofs of Corollary 3.2, Theorem 3.2,
Lemma 4.1 and Lemma 4.2 of Zahl. Outcome (C) of Zahl is not deduced from the global bounds; only the envelope ratio $30/48=5/8$
is compared with Zahl's $\alpha=5/17$.

## 2. The delicate points, and how the text handles them

1. **The wall of Lemma 2.4 (Step 4).** $P=\lambda\prod_aF_a$ is factored over $\mathbb C$ into distinct irreducible factors, $e_a=\deg F_a$,
   $\sum_ae_a\le\Delta$, and $Z(P)=\bigcup_aZ(F_a)$ (the intersection of the $Z(F_a)$ is far smaller; the wall is *not* collapsed to one
   factor). Every wall point is assigned to its first vanishing factor (sets $W_a$) and every circle contained in the wall to its first
   containing factor (families $\mathcal D_a$, which exist by irreducibility of the conic); both are partitions. Mismatched incidences cost
   at most $2\sum_ae_a\le2\Delta$ per circle by Bézout (including the wall points of a circle lying on no factor). For $e_a\le400$, Step 1
   is applied to $(W_a,\mathcal D_a)$ and the results are summed by Hölder to $(m')^{2/3}(uB)^{1/3}+m'+\sum_aN(\mathcal D_a)$, using
   $\sum_{e_a\le400}|\mathcal D_a|^2\le Bu$. For $e_a>400$, the contrapositive of Zahl's Lemma 2.2 on $Z_{\mathbb C}(F_a)$ gives
   $\mathcal E_a$ with $|\mathcal E_a|\le Ae_a^2$ and $I(W_a,\mathcal D_a\setminus\mathcal E_a)\le|W_a|+Ae_a|\mathcal D_a|$. There is
   **one** recursive call, on $\mathcal E=\bigsqcup_{e_a>400}\mathcal E_a$, with $|\mathcal E|\le A\sum_ae_a^2\le A\Delta^2$ (10). No factor
   of $r$ multiplies the point or arc terms.
2. **Arc bookkeeping.** Endpoints and incidences are tagged by their parent circle; arcs that are not needed are discarded. With
   $k_\gamma=|Y\cap\gamma|$ and $I_{\mathrm{open}}(Y,\mathcal D)=\sum_\gamma k_\gamma$, the pseudo-segment property gives
   $\sum_\gamma\binom{k_\gamma}{2}\le\binom{|Y|}{2}$, hence $I_{\mathrm{open}}\le N(\mathcal D)+|Y|\sqrt{N(\mathcal D)}$ and
   $I(Y,\mathcal D)\le3N(\mathcal D)+|Y|\sqrt{N(\mathcal D)}$ (5). The bound with $N(\mathcal D)$ in place of $3N(\mathcal D)$ is false
   (a pencil of circles through two points, each cut at one of them). Step 1 draws the graph with
   $E=\sum_\gamma\max\{|\gamma\cap Y'|-1,0\}\ge I-3N$; the excluded projection directions are closed sets with empty interior (great circles,
   finitely many vertex-pair directions, the sets of Lemma A.2(i), and the 1-dimensional semialgebraic cones from a point to a circle).
3. **The recursion of Lemma 2.4 (Steps 2 and 5).** The greedy selection keeps the threshold $a=C\sqrt u$ fixed during a call; incidences
   missed by the assignment are charged circle by circle (at most $800$ per earlier surface, to circles that survive the removal of the
   group). Equation (7) has the recursive term $I(X',\mathcal R)$ with coefficient exactly $1$, and so has (15); the charge $O(w^{3/2})$
   of the peeling is paid only when $y>w^{3/2}$. The procedure stops when $Y'$ or $\mathcal R$ is empty, when $d<1$ (at cost
   $O(N_{\mathcal D})$ by (5)), or when $\mathcal E$ is empty. Every node satisfies $y'\le Kw^{3/2}$ and $|\mathcal E|\le w/2$ (14), so
   the mixed terms sum geometrically (no $\log u$ factor), the point costs telescope to $m$, and the arc costs are $O(N)$ (a circle is
   charged at most twice).
4. **Cutting (Appendix A).** Fixed generic viewing frames, lift to $\mathbb R^4$, partition of the lifts, wall cuts (the projective closure
   of the lift is tested against $Z^+(P)$; projective Bézout gives at most $4d$ points), base polynomial (with $\Phi=P_v$ when $P_h=1$),
   candidate surfaces, planar cutting of the small candidates, induction on the family size with a guarantee on lenses. The bound
   $|K|\le C_3s^{1-\rho}$ bounds each $|\mathcal C_\omega|^{1-\rho}$ through the increasing function $t\mapsto t^{1-\rho}$; the constants are
   fixed in the order $d\to L,C_3\to s_1\to s_0=\max(1,s_1)\to A\ge\max(2s_0,4C_4)$. In the guarantee, the lifted arcs are taken over the
   closed short arcs, the wall case ($P(p,w(p))=0$, endpoints included) is separated from the cell case, the injectivity of $\pi$ on
   $\tilde C_1\cup\tilde C_2$ is a hypothesis of (iv), and the connecting segment is $\{x\}\times[w'_x,w_x]$. The cap actually used is
   $B_i=\min(u_i,B_0)$ with $B_0=LA\,n/H^3$, $L=\max(400,L_\varepsilon)$.
5. **Exponents and checker.** The exponent of $M_0$ is printed as $1+2(13/69)+(13/69)\varepsilon$; Proposition 4.1 is restricted to
   $0\le h\le b\le1/3$ (larger $b$ already loses on $E_1$; $J=0$ is allowed and only the floor $L\ge1$ is used); the one-scale term is
   $2-3b$ (so $5/4$ at $b=1/4$, minimum of the maximum still $3/2$) in the manuscript and in the checker. The checker tests each of the
   seven printed values individually (requiring lists of length $7$), the one-scale specialization $h=b$, the geometric series of
   Lemma 3.1 as an exact identity (its sum is at most $2+\sqrt2$ times the last term in general, at most $2$ for the sampled values),
   and the Guth–Zahl degree check ($\binom{303}{3}>1729^2$, $2\cdot300<1729/2$, $432<3\cdot1729^{2/3}<433$, $200\cdot2^2=800$).
6. **Statement fidelity, history, bibliography.** The conjecture is stated as exponent $4/3$ in the $\varepsilon$-sense, together with
   Erdős's $\Omega(n^{4/3}\log\log n)$. Corollary 1.2 is referred to as a corollary; the tangent midpoint is charged when two points of a
   cell are at distance two; pool sizes carry an implicit $O_\varepsilon(\cdot)$; the planar fallback of Remark 2.5(b) is compared with
   $103/69+\varepsilon$ (and with $103/69$ only for $\varepsilon<1/39$). Wu and Peng, Zenodo doi:10.5281/zenodo.25048834 (10 December 2026), is cited in Sections 1.2, 1.4 and 4.1; the comparison in Section 1.4 was written from their deposited LaTeX source (release v1.0.0) and their proof was not checked. Bibliography: Zahl, IMRN 2019, no. 20, 6235–6284,
   doi:10.1093/imrn/rnx336; Sharir–Zahl erratum, IMRN 2023, no. 2, 1795–1800, doi:10.1093/imrn/rnab119; arXiv:1706.05118v3
   (28 Feb 2022); Ajtai–Chvátal–Newborn–Szemerédi with the initials M. M. Newborn and E. Szemerédi; Ellenberg–Solymosi–Zahl,
   Discrete Analysis 2016:18, 22 pp. The PDF metadata carries the author's name.

## 3. The places worth attacking first

1. **Lemma 2.4, Steps 2–5.** The first-index assignment of wall points and of circles over all factors; the mismatched count $2\Delta u$;
   the coefficient $1$ on the recursive terms in (7) and (15); the fact that every node's point set satisfies $y'\le Kw^{3/2}$ for its own
   $w$, which is what makes the linear terms telescope and the mixed terms sum geometrically.
2. **Appendix A, guarantee (iv).** Root/gap indices of lifted arcs avoiding the base polynomial, over the closed arcs; the
   injectivity hypothesis; the vertical segment at a common endpoint; the recursive call in the equal-gap case.
3. **Lemma 3.1.** The $3M$ total charge versus the per-sphere count; blocks need not be cells; the term $M$ in the error.
4. **Lemma 3.4.** At most $L|X|$ circles on any zero set of degree $\le L$, reducible or not ($G=\lambda\prod_aF_a^{m_a}$ with distinct
   factors, $\sum_a\deg F_a\le\deg G$), complex coefficients allowed.

## 4. Exponent table (entries $\times 69$; $H=n^{13/69}$, $D=n^{17/69}$)

$J\ll_\varepsilon n^{39/69}$, $M_0\ll_\varepsilon n^{(95+13\varepsilon)/69}$, $U_0\ll_\varepsilon n^{48/69}$, $B_0\ll_\varepsilon n^{30/69}$.

| Term | Base | $\varepsilon$-loss |
|---|---:|---:|
| $nD^{2+\varepsilon}$ | 103 | 17 |
| $n^2/D^3$ | 87 | 0 |
| $(JM_0)^{1/2}U_0^{3/4}$ | 103 | 13/2 |
| $J^{1/3}M_0^{2/3}(U_0B_0)^{1/3}$ | 307/3 | 26/3 |
| $M_0$ | 95 | 13 |
| $JU_0^{4/3+\varepsilon}$ | 103 | 48 |
| $JU_0B_0^{1/2+\varepsilon}$ | 102 | 30 |

All $\le 103+69\varepsilon$. $13E_1+8E_3+2E_6=103/3$ identically, so $103/69$ is the exact optimum of these seven estimates of the scheme
(not a lower bound against refinements of the method); a single-scale version (the substitution $h=b$) gives exactly $3/2$, at $b=1/4$
only. Check mechanically with
`python3 -B verify_exponents.py --self-test && python3 -B verify_exponents.py` (<1 s, exit code 0).

## 5. Limits of the verification performed so far

- **Build (measured).** `main.tex` compiles with Tectonic 0.17.0 (XeTeX-based engine, `amsart`, standard packages only,
  `thebibliography` inline; no separate pdfLaTeX log was inspected locally) to a 46-page PDF: 0 errors, 0 undefined references or citations, 0 hyperref warnings, 0 overfull boxes,
  0 underfull boxes. `\cO` is defined, the three mathematical section titles use `\texorpdfstring`, `\raggedbottom` lets pages end
  short, and `\hypersetup{pdfauthor={Nicolas Fernando Martini}}` sets the author in the PDF metadata. Compile locally
  once more and read the log before circulating.
- The finite checks in `verify_exponents.py` certify arithmetic only; they say nothing about the partitioning or incidence theorems.
- The external theorems (Guth's partitioning for varieties; Guth–Zahl Theorem 1.2 and the results behind Zahl's Lemma 2.2;
  Sharir–Zahl Theorem 1.1; Zahl's Theorems 2.1–2.3) are quoted, not reproved.
- The lower-bound and history statements (§1.2, Remark 1.4) follow the cited sources (Erdős 1960, pp. 165 and 168;
  Kaplan–Matoušek–Safernová–Sharir, pp. 1–2) and should be confirmed against them by a human.
