Review: oeis-a034175 — statement faithful (greedy square-sum sequence is a permutation); no earlier proof found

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
