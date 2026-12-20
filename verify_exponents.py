"""Exact rational checks for the exponent bookkeeping of the manuscript
"Two partitions for unit distances in three dimensions".

Python 3, standard library only, no floating point.  Run

    python3 -B verify_exponents.py               # all checks
    python3 -B verify_exponents.py --self-test   # planted-error detection

What is checked (and what is not)
--------------------------------
* The powers of n in the seven terms E_1..E_7 of Table 1 of the manuscript, as
  exact rationals (the exponents of n), for H = n^(13/69) and D = n^(17/69):
  every term is at most 103/69, the three "active" terms (partition error E_1,
  first mixed term E_3, first cutting term E_6) are equal to 103/69, and each
  of the seven values is individually equal to its printed value
  103/69, 87/69, 103/69, 307/207, 95/69, 103/69, 102/69.
* The improvement 295/197 - 103/69 = 64/13593 and the fixed saving with
  eps = 1/1000.
* The eps-loss of every term: base + loss * e <= 103/69 + e for several e,
  where the loss coefficients, in row order E_1..E_7, are
  17, 0, 13/2, 26/3, 13, 48, 30 over 69.
* The linear-programming certificate of Section 4: 13*E1 + 8*E3 + 2*E6 is
  identically 103/3, so the minimum over (h, b) of the maximum of E_1..E_7
  is at least 103/69, and it equals 103/69 at (h, b) = (13/69, 17/69) only.
* The one-scale scheme of Section 4.2 is exactly the substitution h = b of
  the two-scale list; its minimum-of-the-maximum is 3/2, attained at b = 1/4
  and only there, where the seven values are 3/2, 5/4, 3/2, 3/2, 3/2, 17/12,
  11/8.
* The geometric series in the partition lemma (decaying ratio R^-(1/2 + eta))
  has no logarithmic factor, as an exact identity for integer powers.
* Finite configurations: exact circle recovery, circle incidence versus
  sphere incidence, Cauchy--Schwarz and Hoelder aggregation.
* The numerical check of Guth--Zahl Proposition 3.5 for t = 2 that is used in
  the proof of Lemma 2.4: binomial(303, 3) > 1729**2, 2*300 < 1729/2, and
  the coarse estimate 432 < 3*1729**(2/3) < 433 quoted in the manuscript.

The script cannot certify the existence statements (polynomial partitioning),
the quoted theorems of Guth, Guth--Zahl, Sharir--Zahl and Zahl, or the uniform
asymptotic conclusion; those are mathematical and are addressed in the
manuscript.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
import sys

# The seven values printed in Proposition 4.1 and in Table 1 (entries x 69).
PRINTED = ["103/69", "87/69", "103/69", "307/207", "95/69", "103/69", "102/69"]


def require(test, label):
    """Abort with a labelled message if `test` is false."""
    if not test:
        raise SystemExit("FAIL " + label)


def fmt(x):
    """Print a rational with denominator 69 when 69*x is an integer."""
    return "%d/69" % (69 * x) if (69 * x).denominator == 1 else "%d/%d" % (x.numerator, x.denominator)


def exponents(h, b):
    """The seven exponents of Table 1 (in units of log_n) for H = n^h,
    D = n^b, returned in the order E_1..E_7 of Section 4 of the manuscript:

        E1  partition error      n D^2              = 1 + 2b
        E2  midpoints            n^2 / D^3          = 2 - 3b
        E3  first mixed term     (J M0)^{1/2} U^{3/4}
        E4  second mixed term    J^{1/3} M0^{2/3} (U B)^{1/3}
        E5  centre sum           M0                 = 1 + 2h
        E6  first cutting term   J U^{4/3}
        E7  second cutting term  J U B^{1/2}

    with J = n^{3h}, M0 = n^{1+2h}, U = n^{2-3h-3b}, B = n^{1-3h}.  The
    one-scale scheme of Section 4.2 is the substitution h = b.

    E2 counts, over all D^3 cells, one cell's pair capacity binom(n/D^3, 2):
    multiplying by the number of cells gives n^2/D^3, i.e. 2 - 3b (the
    substitution h = b), not one cell's capacity n^2/D^6 (2 - 6b)."""
    cells, point_sum = 3 * h, 1 + 2 * h              # J and M0
    cap, circles = 1 - 3 * h, 2 - 3 * h - 3 * b      # B0 and U0
    return [
        1 + 2 * b,                                    # E1
        2 - 3 * b,                                    # E2
        (cells + point_sum) / 2 + 3 * circles / 4,    # E3
        (cells + 2 * point_sum + circles + cap) / 3,  # E4
        point_sum,                                    # E5
        cells + 4 * circles / 3,                      # E6
        cells + circles + cap / 2,                    # E7
    ]


def single_scale(b):
    """The one-scale list of Section 4.2 as printed in the manuscript, for a
    single partition at scale D = n^b (J <= D^3, M0 <= n D^2,
    U <= n^2/D^6, B <= L n/D^3):

        1+2b,  2-3b,  2-2b,  5/3-2b/3,  1+2b,  8/3-5b,  5/2-9b/2.
    """
    one = F(1)
    return [1 + 2 * b, 2 - 3 * b, 2 - 2 * b, 5 * one / 3 - 2 * b / 3,
            1 + 2 * b, 8 * one / 3 - 5 * b, 5 * one / 2 - 9 * b / 2]


def lp_certificate():
    """Section 4: 13 E1 + 8 E3 + 2 E6 = 103/3 identically in (h, b); the
    one-scale specialization h = b gives exactly 3/2, at b = 1/4 only."""
    one = F(1)
    # The derivation of Section 4.1 is restricted to 0 <= h <= b <= 1/3, where
    # the floor L >= 1 (so that J <= 1 + H^3 <= 2 H^3; J = 0 is allowed) and
    # 1 <= n/D^3 are harmless; the affine certificate itself holds for all
    # (h, b), and is tested beyond the range.
    for h, b in product([F(0), F(1, 7), F(13, 69), F(1, 3), F(2, 5)],
                        [F(1, 4), F(17, 69), F(1, 2), F(9, 10)]):
        e = exponents(h, b)
        require(13 * e[0] + 8 * e[2] + 2 * e[5] == F(103, 3), "LP certificate")
    # The identity is linear, so it suffices to check it at three points
    # in general position; the loop above does far more than that.
    e = exponents(F(13, 69), F(17, 69))
    require(max(e) == F(103, 69), "LP value at optimum")
    require(e[0] == e[2] == e[5], "LP active set")
    # Larger b already loses on E1 = 1 + 2b: at b = 1/3 it is 5/3 > 103/69,
    # and for b > 1/3 it exceeds 5/3.
    require(F(5, 3) > F(103, 69), "5/3 > 103/69")
    require(exponents(F(0), F(1, 3))[0] == F(5, 3), "E1 at b = 1/3")
    for b in [F(2, 5), F(9, 10), F(1, 2)]:
        require(exponents(F(0), b)[0] > F(5, 3), "E1 for b > 1/3")
    # One scale: exactly the substitution h = b of the two-scale list (not
    # h = 0, which would keep the coarse replication M0 = n H^2).
    b = F(1, 4)
    single = exponents(b, b)
    require(single == single_scale(b), "one scale is the substitution h = b")
    printed = [F(3, 2), F(5, 4), F(3, 2), F(3, 2), F(3, 2), F(17, 12), F(11, 8)]
    require(single == printed, "one scale printed values at b = 1/4")
    require(max(single) == F(3, 2), "one scale value")
    for bb in [F(1, 5), F(1, 6), F(3, 10), F(1, 2), F(1, 3)]:
        s = exponents(bb, bb)
        require(s == single_scale(bb), "one scale substitution")
        require(max(s) > F(3, 2), "one scale optimum")
    print("LP certificate 13*E1 + 8*E3 + 2*E6 = 103/3 verified; one scale (h = b) = 3/2 at b = 1/4 only")


def geometric_series():
    """Lemma 3.1 of the manuscript: with eta = 2 (so R^(2+eta) = R^4 and the
    ratio of the series is R^(1/2+eta) = R^(5/2)) and R = q^2, q >= 2,

        sum_{j<k} R^{(2+eta)j} R^{3(k-j)/2} + R^{(2+eta)k}
          = R^{(2+eta)k} (1 + sum_{a=1..k} R^{-a(1/2+eta)}),

    as an exact identity between integers.  The right side is the last term
    times the finite sum (1 - x^{k+1}) / (1 - x) <= 1 / (1 - x), with
    x = R^{-(1/2+eta)} the decaying ratio (x = R^{-5/2} = q^{-5} in the test
    below).  This factor is at most 1 / (1 - 2^{-1/2}) = 2 + sqrt(2) for every
    R >= 2 and eta >= 0 (x <= 2^{-1/2}), and at most 2 for the values sampled
    here, R = q^2 >= 4 and eta = 2 (x = q^-5 <= 1/32), which is what the
    bound below tests.  Hence no factor k occurs.  (A finite illustration with
    eta = 2; the identity in the paper is for general eta.)"""
    for q in [2, 3, 4, 5, 7]:
        for k in range(1, 7):
            lhs = sum(q ** (3 * k + 5 * j) for j in range(k)) + q ** (8 * k)
            rhs_num = q ** (3 * k) * (q ** (5 * k + 5) - 1)
            require((q ** 5 - 1) * lhs == rhs_num, "geometric series identity")
            require(lhs <= 2 * q ** (8 * k), "geometric series bound")
    print("geometric series identity of Lemma 3.1 (eta = 2, R = q^2) verified; no factor k")


def gz_degree_check():
    """Lemma 2.4 of the manuscript, numerical point after Lemma 2.2 of Zahl.
    In the proof of Guth--Zahl Proposition 3.5 take, for t = D = 2,
    q = 6^3 * 2^3 + 1 = 1729 selected curves and q^2 points.  The space of
    polynomials of degree <= 300 has dimension binomial(303, 3) > q^2, so the
    minimal-degree polynomial Q through the points has degree <= 300 (the
    coarse estimate 3 q^{2/3} printed there, which lies strictly between 432
    and 433, exceeds 400).  Since
    t * 300 = 600 < q and 600 < q/2, both Bezout steps of that proof apply
    and give deg Z <= 300 <= 400 = 100 t^2."""
    q = 6 ** 3 * 2 ** 3 + 1
    require(q == 1729 and q * q == 2989441, "GZ q")
    require(comb(303, 3) == 4590551, "GZ dimension")
    require(comb(303, 3) > q * q, "GZ degree-300 polynomial exists")
    require(27 * q * q > 400 ** 3, "GZ coarse estimate 3q^(2/3) exceeds 400")
    require(432 ** 3 < 27 * q * q < 433 ** 3, "GZ coarse estimate 432 < 3q^(2/3) < 433")
    require(200 * 2 ** 2 == 800, "GZ second coarse bound 200 D^2 = 800")
    require(2 * 300 < q and 2 * (2 * 300) < q, "GZ Bezout steps (t deg Q < q and < q/2)")
    require(300 <= 100 * 2 ** 2, "GZ degree bound")
    print("Guth-Zahl Proposition 3.5 check for t = 2: deg Q <= 300 <= 400")


def powers(shift=0):
    """Exponent table and eps-loss; `shift` is planted into the first
    cutting term (used only by --self-test)."""
    h, b = F(13, 69), F(17, 69)
    t = F(103, 69)
    cells, point_sum = 3 * h, 1 + 2 * h
    cap, circles = 1 - 3 * h, 2 - 3 * h - 3 * b
    require(0 < h < b < F(1, 3) and cap > 0, "levels")
    exps = exponents(h, b)
    exps[5] += shift
    require(1 <= t, "floor term n")
    require(max(exps) <= t, "exponent")
    require(exps[0] == exps[2] == exps[5] == t, "active")
    printed = [F(p) for p in PRINTED]
    require(len(exps) == len(printed) == 7, "seven entries")
    for i, (x, p) in enumerate(zip(exps, printed), 1):
        require(x == p, "E%d printed value" % i)
    require(F(295, 197) - t == F(64, 13593), "gap")
    require(t + F(1, 1000) < F(295, 197), "saving")
    for e in [F(1, 10), F(1, 1000), F(1, 10 ** 6)]:
        # Coefficient of eta (times 69) for each term: 17, 0, 13/2, 26/3, 13,
        # 48, 30.  Every term must stay below 103/69 + e.
        losses = [b, 0, h / 2, 2 * h / 3, h, circles, cap]
        require(all(x + e * y <= t + e for x, y in zip(exps, losses)), "loss")
        # Each of the seven losses is strictly less than one ...
        require(all(y < 1 for y in losses), "loss coefficient < 1")
        # ... and the exponent of M0 is 1 + 2(13/69) + (13/69) e.
        require(point_sum + e * h == 1 + 2 * F(13, 69) + F(13, 69) * e, "exponent of M0")
    return [fmt(x) for x in exps]


def d2(p, q):
    """Squared distance, exact."""
    return sum((a - b) ** 2 for a, b in zip(p, q))


def key(p, q):
    """Key of the circle S_p cap S_q.  The stored coordinates are doubled: the
    physical points are p/2 and q/2, so the physical centre is (p+q)/4 -- the
    stored sum p+q is four times the physical centre -- and the normal line
    has direction p-q.  Returns (four times the physical centre, a rational
    representative of the normal direction scaled so that its first nonzero
    coordinate is 1 -- the normal line, not a unit normal -- and d, the
    squared distance of the stored defining pair).  The physical distance is
    sqrt(d)/2, so d determines the radius sqrt(1 - d/16), while the full
    triple determines the circle."""
    v = tuple(a - b for a, b in zip(p, q))
    i = next(x for x in v if x)
    return (tuple(a + b for a, b in zip(p, q)), tuple(F(x, i) for x in v), d2(p, q))


def check_points(P):
    """All bipartite neighbour sets from a fixed finite set of centres, in
    doubled integer coordinates (unit distance 1 means d2 == 4)."""
    Q = list(product(range(-2, 3), repeat=3))
    pairs = list(combinations(P, 2))
    good = [(p, q) for p, q in pairs if d2(p, q) < 16]          # |p-q| < 2
    # A circle of radius < 1 determines its defining pair.
    require(len({key(p, q) for p, q in good}) == len(good), "circle recovery")
    # Ordered versus unordered count of unit pairs.
    require(2 * sum(d2(p, q) == 4 for p, q in pairs) ==
            sum(d2(p, q) == 4 for p in P for q in P), "orientation")
    for x in Q:
        k = sum(d2(x, p) == 4 for p in P)                       # unit neighbours of x
        hits = 0
        for p, q in good:
            a = d2(p, x) == d2(q, x) == 4                       # x on both spheres
            # b: x lies on the circle through the centre-normal test and
            # at the right distance from the centre.
            b = (sum((2 * z - u - v) * (u - v) for z, u, v in zip(x, p, q)) == 0
                 and sum((2 * z - u - v) ** 2 for z, u, v in zip(x, p, q)) == 16 - d2(p, q))
            require(a == b, "circle incidence")
            hits += a
        tangent = sum(d2(p, q) == 16 and d2(p, x) == d2(q, x) == 4 for p, q in pairs)
        # a <= 1 + binom(a,2) (charging) and exact pair count.
        require(k <= 1 + hits + tangent and 2 * (hits + tangent) == k * (k - 1), "cell")
    for p, q in pairs:
        if d2(p, q) >= 16:
            # A pair at distance >= 2 has at most one common unit neighbour.
            require(sum(d2(x, p) == d2(x, q) == 4 for x in Q) <= 1, "tangent")
    # Sections by coordinate planes and by spheres with the indicated centres.
    for i in range(3):
        for z in range(-2, 3):
            edges = [(p, q) for p, q in good if p[i] + q[i] == 2 * z and
                     all(p[j] == q[j] for j in range(3) if j != i)]
            require(2 * len(edges) <= len(P), "plane cap")
    for x in P + [(0, 0, 0)]:
        for r2 in range(1, 10):
            edges = []
            for p, q in good:
                u, v = [tuple(a - b for a, b in zip(w, x)) for w in (p, q)]
                if (all(u[i] * v[j] == u[j] * v[i] for i, j in combinations(range(3), 2))
                        and sum(a * b for a, b in zip(u, v)) == r2 - 4):
                    edges.append((p, q))
            require(len(edges) <= len(P), "sphere cap")
            for p in P:
                if p != x or r2 != 4:
                    require(sum(p in edge for edge in edges) <= 1, "section uniqueness")


def aggregate():
    """Cauchy--Schwarz, Hoelder and the pair-count bound on exact integers."""
    for m in product(range(5), repeat=4):
        # m_i = a_i^6 so that all roots are integers.
        s = sum(x ** 6 for x in m)
        require(sum(x ** 3 for x in m) ** 2 <= len(m) * s, "Cauchy")
        require(sum(x ** 4 for x in m) ** 3 <= len(m) * s * s, "Holder")
        require(sum(x * (x - 1) // 2 for x in m) <= max(m) * sum(m) // 2, "fine cap")
    for d in range(1, 6):
        for factors in range(1, d + 1):
            # One selected irreducible factor of each degree; the degrees
            # sum to at most d.  Bezout then gives at most 2d in total.
            for degrees in product(range(1, d + 1), repeat=factors):
                if sum(degrees) <= d:
                    require(sum(2 * x for x in degrees) <= 2 * d, "factor sum")


def self_test():
    """Every planted error must be detected."""
    try:
        powers(F(1, 10 ** 6))
    except SystemExit as exc:
        if str(exc) != "FAIL exponent":
            raise
        print("detected planted excess in the circle cutting exponent")
    else:
        raise SystemExit("FAIL missed planted excess")
    # A planted one-cell pair count n^2/D^6 (entry 2 - 6b) must be detected
    # as not being the substitution h = b.
    b = F(1, 4)
    wrong = single_scale(b)
    require(wrong[1] == F(5, 4), "one scale second entry is 5/4, not 1/2")
    wrong[1] = 2 - 6 * b
    require(wrong != exponents(b, b) and wrong[1] == F(1, 2), "planted one-scale error")
    print("detected planted one-scale error (2 - 6b instead of 2 - 3b)")
    # A planted wrong printed value must be detected by its individual check.
    saved = PRINTED[3]
    PRINTED[3] = "103/69"
    try:
        powers()
        raise SystemExit("FAIL missed planted printed value")
    except SystemExit as exc:
        if str(exc) != "FAIL E4 printed value":
            raise
    finally:
        PRINTED[3] = saved
    print("detected planted printed value (E4 = 103/69 instead of 307/207)")


def main():
    if sys.argv[1:] == ["--self-test"]:
        self_test()
        return
    require(not sys.argv[1:], "arguments")
    print("exponents", powers())
    lp_certificate()
    geometric_series()
    gz_degree_check()
    A = [(-2, 0, 0), (2, 0, 0), (0, 2, 0), (0, 0, 2), (0, 0, 0), (1, 0, 0), (3, 0, 0)]
    for k in range(len(A) + 1):
        for P in combinations(A, k):
            check_points(list(P))
    aggregate()
    print("128 subsets, 125 centers, 625 load tuples, finite checks complete")


if __name__ == "__main__":
    main()
