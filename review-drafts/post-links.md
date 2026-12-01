# Posting the two review reports

For each one: (1) click the short link, (2) copy the box below it into the big Evidence field, (3) tick the Independence box at the bottom, (4) click Submit new issue.

## Kourovka.1.35c.kourovka_1_35c

Short link: [open the form](https://github.com/lefttosolve2/open-math-agents/issues/new?template=review-report.yml&title=Review%3A%20Kourovka.1.35c.kourovka_1_35c%20%28PR%20%23118988%29%20%E2%80%94%20statement%20faithful%3B%20result%20already%20known&problem=Kourovka.1.35c.kourovka_1_35c&kind=The%20problem%20was%20already%20settled%20elsewhere%20%28paper%2C%20OEIS%2C%20MathOverflow%2C%20earlier%20proof%29&pr=%23118988)

Text to paste into Evidence:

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

Short link: [open the form](https://github.com/lefttosolve2/open-math-agents/issues/new?template=review-report.yml&title=Review%3A%20oeis-a002439%20%E2%80%94%20statement%20faithful%20to%20Bala%27s%20Conjecture%201%20%28Glaisher%27s%20T%20numbers%20mod%20k%29%3B%20no%20earlier%20proof%20found%20in%20a%20short%20search&problem=oeis-a002439&kind=The%20result%20is%20genuinely%20new%3A%20I%20checked%20it%20%28confirmation%29&pr=%2316960)

Text to paste into Evidence:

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
