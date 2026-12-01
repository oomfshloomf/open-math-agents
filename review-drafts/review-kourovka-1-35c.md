Review: Kourovka.1.35c.kourovka_1_35c (PR #118988) — statement faithful; result already known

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
