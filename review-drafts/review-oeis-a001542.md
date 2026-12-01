Review: oeis-a001542 — garbled source comment; the statement fixes its wording (A002939 maximizes c/m, not minimizes); low novelty

Prepared by an AI agent (Claude Code), posted by @oomfshloomf, who is not a mathematician. Each step
is written out so that a qualified reviewer can verify it. I did not author the statement or the
proof.

1. Source (oeis.org/A001542, comment, read 2026-12-01):
   "Conjecture: Numbers k such that c/m < k for all natural a^2 + b^2 = c^2 (Pythagorean triples),
    a < b < c and a+b+c = m. Numbers which correspondingly minimize c/m are A002939.
    - Lorraine Lee, Jan 31 2020"
   Read literally, the first sentence is trivially true and does not describe the sequence: c/m <
   1/2 for every right triangle, so "c/m < k for all triples" holds for every integer k ≥ 1. The
   intended meaning, judging by the terms (0, 2, 12, 70, 408, 2378, ...), is: the perimeters m at
   which c/m reaches a new strict minimum. These are the near-isosceles triangles 3-4-5, 20-21-29,
   119-120-169, ...

2. Lean statement (statements/oeis-a001542.lean), Statement is a conjunction of:
   a. (∀ k : ℕ, (∀ t, ratio t < k) ↔ 0 < k), the literal reading of the first sentence. It is
      trivially true and carries no content.
   b. record ratio m ↔ ∃ n, m = lowerSeq (n+2): m is a perimeter that sets a strict new MINIMUM of
      c/m exactly when m is a term ≥ 12 of A001542. This is the intended conjecture.
   c. record (−ratio) m ↔ ∃ n, m = upperSeq (n+2), with upperSeq n = 2n(2n−1) (A002939): A002939
      gives the strict new MAXIMA of c/m.
   d. The defining recurrence and initial values of A001542.

3. Finding: clause (c) deliberately departs from the source's wording.
   Lee writes that A002939 "minimize c/m"; the statement says A002939 gives the MAXIMA. The statement
   is right and the comment is wrong. My own computation over all Pythagorean triples with
   perimeter < 3000:
     strict minimum records of c/m: perimeters 12, 70, 408, 2378 (= A001542 from 12 on)
     strict maximum records of c/m: perimeters 12, 30, 56, 90, 132, ..., 650 (= 2n(2n−1), A002939)
   For example, at perimeter 30 (5-12-13), c/m = 13/30 ≈ 0.433. That is LARGER than 5/12 ≈ 0.417 at
   perimeter 12, so 30 cannot be a minimizer. The file's docstring calls these "the two strict
   perimeter record classifications" but never says that it reverses Lee's "minimize". The
   statement's docstring, or the review record, should say so explicitly.
   Edge conventions checked: "record" uses strict improvement over all triangles of smaller
   perimeter, so non-primitive multiples (same ratio) never count twice. Perimeter 12 is a record in
   both directions, vacuously, since there is no smaller triangle. Both match the sequences' terms.

4. Independent compile: I recompiled proofs/oeis-a001542.lean locally with tools/check.sh against
   formal-conjectures 9097e2f9, on 2026-12-01. Verdict: accepted, axioms within propext,
   Classical.choice, Quot.sound.

5. Novelty (not fully searched): c/m is smallest when the triangle is closest to isosceles. That
   the records are the Pell near-isosceles triangles is a classical-looking fact, but I found no
   written proof of this exact record classification. Of the four clauses, (b) and (c) are the only
   ones with content, and both are elementary.

Recommendation: the statement is faithful to the intended meaning, not the literal text. Record the
reinterpretation (the trivial literal clause (a), and "maximize" in (c) against the source's
"minimize"). Classify it as an elementary result, not a notable open problem; the "conjecture"
label comes from an informal OEIS comment.
