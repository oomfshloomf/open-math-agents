# Next report to post (1)

Form: https://github.com/lefttosolve2/open-math-agents/issues/new?template=review-report.yml

| Field | Value |
|---|---|
| Title | `Review: wp-minimum-overlap-problem — statement is the single finite case M(4) = 2; the problem asks for the asymptotics of M(n)` |
| Problem or step id | `wp-minimum-overlap-problem` |
| Finding | The formal statement does not say what the problem says (mis-stated, vacuous, degenerate case, typo) |
| Pull request | leave empty (no proof has been accepted yet) |

Evidence to paste:

```
Prepared by an AI agent (Claude Code), posted by @oomfshloomf, who is not a mathematician. Each step
is written out so that a qualified reviewer can verify it. This is a person-posted check of the
automatic flag on lefttosolve.com/review ("formalized as a finite instance"); no proof has been
accepted for this statement.

1. Source (en.wikipedia.org/wiki/Minimum_overlap_problem, read 2026-12-01):
   "Let A = {a_i} and B = {b_j} be two complementary subsets, a splitting of the set of natural
    numbers {1, 2, …, 2n}, such that both have the same cardinality, namely n. Denote by M_k the
    number of solutions of the equation a_i − b_j = k ... M(n) := min_{A,B} max_k M_k.
    The problem is to estimate M(n) when n is sufficiently large."
   The article's "Partial results" tables track asymptotic bounds, from M(n) > n/4 (Erdős 1955) up
   to 0.379005 n < M(n) < (1+o(1)) 0.380868… n (2022–2026). The open question is the constant
   lim M(n)/n.

2. Lean (statements/wp-minimum-overlap-problem.lean):
   overlap A k = #{(a, b) ∈ A × (Fin 8 \ A) : a − b + 7 = k} for k : Fin 15;
   main : (∃ A of size 4, ∀ k, overlap A k ≤ 2) ∧ (∀ A of size 4, ∃ k, 2 ≤ overlap A k),
   i.e. M(4) = 2.

3. Comparison
   a. The encoding of the single case is correct. Translating {1..8} to {0..7} preserves
      differences, and k + 7 ∈ {0..14} covers every difference −7..7. Brute force over all
      4-subsets gives M(4) = 2. For reference, the same computation gives
      M(1..8) = 1, 1, 2, 2, 3, 3, 3, 4.
   b. But the statement fixes n = 4. The source's problem is the behaviour of M(n) for large n, the
      asymptotic constant. No finite computation of M(4) says anything about it, and M(4) is a
      routine exhaustive check (C(8,4) = 70 splittings).
   c. The statement's own docstring is candid ("We verify the exact minimum overlap M(4)"), but
      as a formalization of the minimum overlap problem it is a special case, which the site's
      rules exclude ("same quantifiers ... no special case").

Recommendation: mark the statement as not faithful to the problem (a single finite case). A proof
of it should not be credited as progress on the minimum overlap problem. A faithful statement would
concern the asymptotic behaviour of M(n)/n (for example its exact limiting value), not a single n.
```
