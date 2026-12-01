Review: oeis-a002439 — statement faithful to Bala's Conjecture 1 (Glaisher's T numbers mod k); no earlier proof found in a short search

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
