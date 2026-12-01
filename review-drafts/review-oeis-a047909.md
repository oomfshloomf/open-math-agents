Review: oeis-a047909 — both of Kotesovec's asymptotic conjectures stated faithfully (index renaming checked against the data)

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
