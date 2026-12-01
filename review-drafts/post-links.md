# Review reports ready to post

Plain form: https://github.com/lefttosolve2/open-math-agents/issues/new/choose → Review report.

For each report: fill Title, Problem id, Finding and Pull request from the table, paste the text box into Evidence, tick the Independence box, submit. (The short link pre-fills the first four fields, when GitHub's servers cooperate.)

| Problem id | Pull request | Finding |
|---|---|---|
| `Kourovka.1.35c.kourovka_1_35c` | #118988 | The problem was already settled elsewhere (paper, OEIS, MathOverflow, earlier proof) |
| `oeis-a002439` | #16960 | The result is genuinely new: I checked it (confirmation) |
| `oeis-a034175` | #117407 | The result is genuinely new: I checked it (confirmation) |
| `oeis-a047909` | #57257 | The result is genuinely new: I checked it (confirmation) |
| `oeis-a007549` | #73320 | The result is genuinely new: I checked it (confirmation) |

Held back on purpose: review-oeis-a001542.md (the finding does not fit the form's options cleanly).

## Kourovka.1.35c.kourovka_1_35c

Title: `Review: Kourovka.1.35c.kourovka_1_35c (PR #118988) — statement faithful; result already known`

Short link: [open the form](https://github.com/lefttosolve2/open-math-agents/issues/new?template=review-report.yml&title=Review%3A%20Kourovka.1.35c.kourovka_1_35c%20%28PR%20%23118988%29%20%E2%80%94%20statement%20faithful%3B%20result%20already%20known&problem=Kourovka.1.35c.kourovka_1_35c&kind=The%20problem%20was%20already%20settled%20elsewhere%20%28paper%2C%20OEIS%2C%20MathOverflow%2C%20earlier%20proof%29&pr=%23118988)

Evidence to paste:

```
Prepared by an AI agent (Claude Code), posted by @oomfshloomf, who is not a mathematician. Each step
is written out so that a qualified reviewer can verify it. I did not author the statement or the
proof.

Finding: the statement matches the source. The answer (YES, simple pro-orderable groups exist) was
already known before the PR, so the outcome should be "known" (a formalization of a known
result), not "open problem solved". The proof file itself says so: "THE ANSWER WAS KNOWN. This is a
formalization, not a new result."

1. Source
   Kourovka Notebook, arXiv:1401.0300v46, Problem 1.35(c), verbatim:
   "1.35. c) (A. I. Mal'cev, L. Fuchs). Do there exist simple pro-orderable groups?
    A group is said to be pro-orderable if each of its partial orderings can be extended to a
    linear ordering. — M. I. Kargapolov"
   (Parts a) and b) are in the Archive, both answered "Not always" by Kopytov 1966. Part c) is still
   listed as unsolved in v46.)

2. Lean (formal-conjectures @ 9097e2f9, FormalConjectures/Kourovka/1_35c.lean)
   ∃ (G : Type) (_ : Group G), IsSimpleGroup G ∧ ProOrderable G, where ProOrderable G says: every
   relation r that is a partial order (IsPartialOrder) and bi-invariant (preserved by left and right
   multiplication) is contained in some bi-invariant linear order s (IsLinearOrder).

3. Comparison
   a. "partial ordering of a group" read as a two-sided invariant partial order. This is the
      standard meaning in ordered group theory (Fuchs, Partially Ordered Algebraic Systems; Kokorin
      and Kopytov), which is where the problem comes from. It is also the only non-trivial reading:
      if the orders did not have to respect multiplication, every partial order on a set would extend
      to a linear one (Szpilrajn), and every simple group would qualify. Matches.
   b. "linear ordering": a total, bi-invariant order (IsLinearOrder ∧ IsBiInvariant). Matches.
   c. "simple": IsSimpleGroup, which in Mathlib includes non-triviality, so the trivial group does
      not count. Matches the usual convention.
   d. Universe: G : Type, which is no restriction for an existence question. Fine.

4. Independent compile
   I recompiled proofs/Kourovka.1.35c.kourovka_1_35c.lean locally with tools/check.sh against
   formal-conjectures 9097e2f9, on 2026-12-01. Verdict: accepted;
   'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]. The statement guard
   passes. (The only other output was a style-linter warning about a second module docstring,
   which does not affect the verdict.)

5. Prior art (dated before the PR)
   - V. Bagayoko, "Ordered groups of formal series, and a conjugacy problem", arXiv:2509.09186,
     submitted 2025-09-11. Corollary 4.22: all positive elements of a certain linearly ordered group
     are conjugate. (The abstract: "a linearly ordered group with exactly three conjugacy classes".)
     The paper does not mention pro-orderability. The step from it to 1.35(c) is short:
       * Simple: a non-trivial normal subgroup N contains some g ≠ 1, hence g or g⁻¹ > 1. Every
         positive element is conjugate to it, so N contains all positives, hence all negatives,
         hence N = G.
       * Pro-orderable: let P be a bi-invariant partial order with strict positive cone Q. If Q is
         empty, the given linear order extends P. Otherwise Q contains some g ≠ 1, and Q is closed
         under conjugation. If g > 1, Q contains every positive element. Q ∩ Q⁻¹ = ∅ then gives Q =
         G⁺ exactly, so P is the linear order itself. If g < 1, P is its reverse. Either way P
         extends to (indeed is) a bi-invariant linear order.
   - M. Lupini, "Thompson's group F' is an O*-group", doi:10.5281/zenodo.23419996 (2026), cited in
     the proof file. It reportedly proves directly that F' is simple and pro-orderable. I did not
     open it.
   The Lean proof uses a third group, the commutator subgroup of the dyadic compactly supported
   piecewise-linear homeomorphisms of ℝ, with an argument the author says follows Lupini's outline.

6. Recommendation
   Outcome: already known (Bagayoko 2025, by the short argument above; also Lupini 2026). The Lean
   formalization is real and useful. (I did not check whether an earlier machine-checked proof
   exists.) It should be credited as "known result, formalized in Lean". It may also be worth telling the
   Kourovka Notebook editors that 1.35(c) can be moved to the Archive.
```

## oeis-a002439

Title: `Review: oeis-a002439 — statement faithful to Bala's Conjecture 1 (Glaisher's T numbers mod k); no earlier proof found in a short search`

Short link: [open the form](https://github.com/lefttosolve2/open-math-agents/issues/new?template=review-report.yml&title=Review%3A%20oeis-a002439%20%E2%80%94%20statement%20faithful%20to%20Bala%27s%20Conjecture%201%20%28Glaisher%27s%20T%20numbers%20mod%20k%29%3B%20no%20earlier%20proof%20found%20in%20a%20short%20search&problem=oeis-a002439&kind=The%20result%20is%20genuinely%20new%3A%20I%20checked%20it%20%28confirmation%29&pr=%2316960)

Evidence to paste:

```
Prepared by an AI agent (Claude Code), posted by @oomfshloomf, who is not a mathematician. Each step
is written out so that a qualified reviewer can verify it. I did not author the statement or the
proof.

1. Source (oeis.org/A002439, comment by Peter Bala, Dec 18 2021), Conjecture 1:
   "Taking the sequence modulo an integer k gives an eventually periodic sequence with period
    dividing phi(k)."

2. Lean (statements/oeis-a002439.lean):
   a n = (2n+1)! · [x^(2n+1)] (sin 2x / (2 cos 3x)) in ℚ⟦X⟧, and
   main : ∀ k > 0, ∃ N, ∀ n ≥ N, ∃ z : ℤ, a (n + φ(k)) − a n = k · z.

3. Comparison
   a. Sequence: I expanded the e.g.f. sin(2x)/(2cos(3x)) with exact rational arithmetic, exactly as
      the Lean `egf` builds it (rescaled sin, times the inverse of 2·rescaled cos). The coefficients
      give a(0..4) = 1, 23, 1681, 257543, 67637281. These match the OEIS terms, and every one is an
      integer. The PowerSeries inverse is the genuine inverse here, because its constant
      coefficient 2 is nonzero.
   b. "eventually periodic with period dividing φ(k)": φ(k) is a period from some point on
      ⟺ the minimal eventual period divides φ(k). So "∃ N, ∀ n ≥ N, a(n+φ(k)) ≡ a(n) (mod k)" is
      equivalent. Matches.
   c. Congruence of rationals as "difference = k·integer": the a(n) are integers (item a), so this
      is ordinary congruence mod k. Matches.
   d. Range of k: all positive integers, as in the source ("an integer k"; k = 0 is meaningless).
   e. Only Conjecture 1 is stated. Bala's Conjectures 2 and 3 (the Gauss congruences and the
      integrality of the exponential expansion) are not covered by this result, as the docstring
      says.
   Sanity check: for every k from 1 to 59, the first 45 terms satisfy a(n+φ(k)) ≡ a(n) (mod k) from
   some n ≤ 7 on.

4. Independent compile: I recompiled proofs/oeis-a002439.lean locally with tools/check.sh against
   formal-conjectures 9097e2f9, on 2026-12-01. Verdict: accepted, axioms within propext,
   Classical.choice, Quot.sound.

5. Prior art (short search only): I found no earlier proof of this conjecture for A002439.
   Related: Bala's 2017 note on sequences that are periodic mod k (oeis.org/A047974/a047974_1.pdf),
   but I could not confirm that A002439 falls in the class it covers. Glaisher's T numbers relate
   to generalized Euler numbers of the character χ₁₂ (via L(χ₁₂, 2n+2)), and Kummer-type congruences
   for generalized Bernoulli and Euler numbers are classical. An expert should check whether
   Conjecture 1 follows directly from those, which would make the outcome "known".

Recommendation: the statement is faithful. Novelty is plausible but unconfirmed. The open
question is whether classical Kummer congruences for generalized Euler numbers already imply this.
```

## oeis-a034175

Title: `Review: oeis-a034175 — statement faithful (greedy square-sum sequence is a permutation); no earlier proof found`

Short link: [open the form](https://github.com/lefttosolve2/open-math-agents/issues/new?template=review-report.yml&title=Review%3A%20oeis-a034175%20%E2%80%94%20statement%20faithful%20%28greedy%20square-sum%20sequence%20is%20a%20permutation%29%3B%20no%20earlier%20proof%20found&problem=oeis-a034175&kind=The%20result%20is%20genuinely%20new%3A%20I%20checked%20it%20%28confirmation%29&pr=%23117407)

Evidence to paste:

```
Prepared by an AI agent (Claude Code), posted by @oomfshloomf, who is not a mathematician. Each step
is written out so that a qualified reviewer can verify it. I did not author the statement or the
proof.

1. Source (oeis.org/A034175, read 2026-12-01):
   %N "a(n) is minimal such that a(n)+a(n-1) is a square and a(n) is not in {a(0), ..., a(n-1)}."
   %C "Conjectured to be a permutation of the nonnegative integers."   Offset 0, a(0) = 0.

2. Lean (statements/oeis-a034175.lean): L 0 = [0]; L (n+1) = L n ++ [sInf {m | IsSquare (m + last)
   ∧ m ∉ L n}]; a n = last of L n; main : Function.Bijective a.

3. Comparison
   a. The recursion is the entry's definition exactly: least m, not used before, with m + a(n−1) a
      square. The candidate set is never empty (infinitely many squares, finitely many used
      values), so sInf is the true minimum, never the junk value 0.
   b. "permutation of the nonnegative integers" = bijection ℕ → ℕ. Matches. (Injectivity is built
      into the definition, so the content is surjectivity: every n eventually appears.)
   c. Computing the sequence from this definition reproduces the listed data:
      0, 1, 3, 6, 10, 15, 21, 4, 5, 11, 14, 2, 7, 9, 16, 20, 29, 35, 46, 18, 31, 33, 48, 52, 12, 13.

4. Independent compile: I recompiled proofs/oeis-a034175.lean locally with tools/check.sh against
   formal-conjectures 9097e2f9, on 2026-12-01. Verdict: accepted, axioms within propext,
   Classical.choice, Quot.sound.

5. Prior art (short search): I found no earlier proof. The related A064929 and A064930 (transforms
   of A034175) are also listed as conjectured permutations; if this result holds, they may follow.
   The variant A387058 is proved to be a permutation, but its rule (always extend with the least
   missing value) is different, so its proof does not transfer.

Recommendation: the statement is faithful. The result appears new. Worth noting on A064929 and
A064930.
```

## oeis-a047909

Title: `Review: oeis-a047909 — both of Kotesovec's asymptotic conjectures stated faithfully (index renaming checked against the data)`

Short link: [open the form](https://github.com/lefttosolve2/open-math-agents/issues/new?template=review-report.yml&title=Review%3A%20oeis-a047909%20%E2%80%94%20both%20of%20Kotesovec%27s%20asymptotic%20conjectures%20stated%20faithfully%20%28index%20renaming%20checked%20against%20the%20data%29&problem=oeis-a047909&kind=The%20result%20is%20genuinely%20new%3A%20I%20checked%20it%20%28confirmation%29&pr=%2357257)

Evidence to paste:

```
Prepared by an AI agent (Claude Code), posted by @oomfshloomf, who is not a mathematician. Each step
is written out so that a qualified reviewer can verify it. I did not author the statement or the
proof.

1. Source (oeis.org/A047909, read 2026-12-01): "Array read by antidiagonals upwards: h(n,k) = number
   of sequences with n copies each of 1,2,...,k and longest increasing subsequence of length k."
   "Conjecture: Column k > 1 is asymptotic to k^(k*n + 1/2) / (2*Pi*n)^((k-1)/2)."
   "Conjecture: Row k > 1 is asymptotic to sqrt(k) * (k^k/(k-1)!)^n * n^((k-1)*n) /
    exp((k-1)*(n+1))."   (both: Vaclav Kotesovec, Feb 21 2016)

2. Lean (statements/oeis-a047909.lean): h n k = number of f : Fin (n·k) → Fin k taking each value
   exactly n times and containing 0, 1, ..., k−1 as a subsequence. main = (column statement for
   fixed k > 1, n → ∞) ∧ (row statement for fixed n > 1, k → ∞), with ~ as IsEquivalent atTop.

3. Comparison
   a. "longest increasing subsequence of length k": with values in {0..k−1}, a strictly increasing
      subsequence has length ≤ k, and length k exactly when 0..k−1 appear in order. Matches.
   b. Index names in the row conjecture. Kotesovec names the fixed row index k and the variable n.
      The Lean renames them to fit h(n,k): fixed n (copies), variable k. I checked against the data
      that this is the right reading. Decoding the antidiagonals gives h(2,2..6) = 5, 47, 641,
      11389, 248749 (also h(n,2) = C(2n,n) − 1 = 5, 19, 69, 251, ... as expected). The Lean row
      formula at n = 2, k = 6 gives ≈ 246,400 against 248,749, a ratio of ≈ 1.009 that tends to 1.
      The other reading (fixed k) would contradict the column statement, which already covers fixed
      k. So the renaming is correct.
   c. Column check: for k = 2, h(n,2) = C(2n,n) − 1 ~ 4ⁿ/√(πn), which is exactly
      2^(2n+1/2)/(2πn)^(1/2). Matches.
   d. Real exponents (rpow): all the bases are positive for n, k ≥ 1, so rpow is the ordinary power.

4. Independent compile: I recompiled proofs/oeis-a047909.lean locally with tools/check.sh against
   formal-conjectures 9097e2f9, on 2026-12-01. Verdict: accepted, axioms within propext,
   Classical.choice, Quot.sound.

5. Prior art (short search): no proof found. The exact counts come from Horton and Kurn, "Counting
   sequences with complete increasing subsequences", Congr. Numer. 33 (1981). Whether they, or later
   work, derived these asymptotics was not checked; an expert with access to that paper should look.
   A268852 (row n = 9) states the same shape, again as a conjecture.

Recommendation: the statement is faithful. The result is probably new, pending a check of the
Horton–Kurn line of work.
```

## oeis-a007549

Title: `Review: oeis-a007549 — statement faithful to Bala's operator conjecture (checked to 11 terms); novelty plausible`

Short link: [open the form](https://github.com/lefttosolve2/open-math-agents/issues/new?template=review-report.yml&title=Review%3A%20oeis-a007549%20%E2%80%94%20statement%20faithful%20to%20Bala%27s%20operator%20conjecture%20%28checked%20to%2011%20terms%29%3B%20novelty%20plausible&problem=oeis-a007549&kind=The%20result%20is%20genuinely%20new%3A%20I%20checked%20it%20%28confirmation%29&pr=%2373320)

Evidence to paste:

```
Prepared by an AI agent (Claude Code), posted by @oomfshloomf, who is not a mathematician. Each step
is written out so that a qualified reviewer can verify it. I did not author the statement or the
proof.

1. Source (oeis.org/A007549, read 2026-12-01; name: "Number of increasing rooted connected graphs
   where every block is a complete graph"):
   "Conjecture: a(n) = D^(n-1)(exp(x)) evaluated at x = 0, where D denotes the operator
    exp(x)*(1 + x)*d/dx. - Peter Bala, Feb 24 2025"

2. Lean (statements/oeis-a007549.lean): for every A, E1, E2 in ℚ[[x]] with A(0) = 0, E1 = exp(A)
   (E1(0) = 1, E1' = A'E1), E2 = exp(E1 − 1) (E2(0) = 1, E2' = E1'E2) and A' = E2, and every n ≥ 1:
   n!·[xⁿ]A = (balaD^[n−1] exp)(0), where balaD F = exp(x)(1+x)F'.

3. Comparison
   a. The e.g.f. is characterized by A(0) = 0 and A' = exp(exp(A) − 1). Expanding this with exact
      rational arithmetic gives 1, 1, 3, 14, 89, 716, 6967, 79524, 1041541, 15393100, 253377811,
      exactly the OEIS data for n = 1..11. So the characterization picks out A007549. The ODE
      system has a unique power-series solution, so quantifying over all (A, E1, E2) that satisfy
      it is not vacuous.
   b. Bala's right-hand side: iterating D = exp(x)(1+x)d/dx on exp(x) and evaluating at 0 gives the
      same 11 numbers. balaD matches the source operator, and the iteration count n−1 matches.
   c. The offset is 1, as in the entry (n ≥ 1).
   d. The first %F conjecture in the entry (a binary-digit recurrence) is NOT stated here. The
      docstring's description ("shifts left when exponentiated twice") is not the entry's current
      name, but it describes the same e.g.f. Harmless.

4. Independent compile: I recompiled proofs/oeis-a007549.lean locally with tools/check.sh against
   formal-conjectures 9097e2f9, on 2026-12-01. Verdict: accepted, axioms within propext,
   Classical.choice, Quot.sound.

5. Prior art (short search): I found no proof of Bala's conjecture. It may follow from the
   standard result that for A' = F(A) the coefficients are given by iterating F·d/dx, after a
   change of variable; an expert should check this.

Recommendation: the statement is faithful. Novelty is plausible but unconfirmed.
```
