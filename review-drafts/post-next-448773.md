# Report to post: mo-448773

Form: https://github.com/lefttosolve2/open-math-agents/issues/new/choose → "Review report (statement or result)"

| Field | Value |
|---|---|
| Title | `Review: mo-448773 — statement faithful (4D rigid body, one rigid thruster, f ≥ 0); unanswered on MO and MSE; closest prior art (Sarychev 2009) does not cover it` |
| Problem or step id | `mo-448773` |
| Finding | The result is genuinely new: I checked it (confirmation) |
| Pull request | `#103451` |

Evidence to paste:

```
Prepared by an AI agent (Claude Code), posted by @oomfshloomf, who is not a mathematician. Each step
is written out so that a qualified reviewer can verify it. I did not author the statement or the
proof.

1. Source: mathoverflow.net/questions/448773 (asked 2023-06-13, edited 2024-11-20), copied from
   math.stackexchange.com/questions/4472850 (asked 2022-06-15; four bounties). Read via the Stack
   Exchange API on 2026-12-01: 0 answers on MO, 0 answers on MSE, and 2 MO comments, both about
   formatting.
   "Let M be a symmetric positive-definite 4×4 matrix, and T = f r^T − r f^T ... Euler's equation
    {M, Ω'(t)} + [Ω(t), {M, Ω(t)}] = f(t) T where f(t) ≥ 0 is a function (continuous,
    piecewise-constant, or just integrable) ... Question: Can M and T be chosen such that, for
    any two antisymmetric 4×4 matrices Ω0 and Ω1, there exist t1 > 0 and f such that the solution
    Ω to Euler's equation with initial value Ω(0) = Ω0 has final value Ω(t1) = Ω1?"
   (The question adds that Dirac-delta controls "may" be used to simplify; that is optional.)

2. Lean (statements/mo-448773.lean): ∃ M force arm, M.PosDef ∧ (with T := vecMulVec force arm −
   vecMulVec arm force) ∀ Ω0 Ω1 skew, CanReach M T Ω0 Ω1, where CanReach asks for duration > 0, a
   throttle that is ≥ 0 and interval-integrable, a continuous skew Ω with Ω(0) = Ω0 and
   Ω(duration) = Ω1, and, for every t, L(Ω(t)) = L(Ω0) + ∫₀ᵗ (throttle·T − [Ω, L(Ω)]) with
   L(Ω) = MΩ + ΩM.

3. Comparison, term by term
   a. L(Ω) = MΩ + ΩM = {M, Ω}, and dL/dt = {M, Ω'} because M is constant. So the integral equation
      is exactly the integrated form of {M,Ω'} + [Ω,{M,Ω}] = fT. The sign of the commutator
      matches.
   b. T = force·arm^T − arm·force^T = f r^T − r f^T: one rigid thruster, a rank-2 ("simple")
      antisymmetric matrix. Matches.
   c. M.PosDef for real matrices includes symmetry. f ≥ 0 and integrable matches "just
      integrable". Ω continuous with the integral equation is the standard (Carathéodory) solution
      notion; the integrand is integrable, so the integral is not a junk value.
   d. Quantifiers: ∃ M, T, ∀ Ω0, Ω1, ∃ t1 > 0, f. Matches. Using functions rather than Dirac deltas
      is the stricter reading, so nothing is weakened.
   e. The proof's witness: M = diag(1, 1/2, 1/5, 1/20) (distinct entries, as the question shows is
      necessary), force = (1, 1/4, −1/20, 0), arm = (0, −1/5, 2/5, 1). These are the values
      passed to OMA.solution. The proof is computer-assisted inside Lean (its section headers):
      an explicit 400-step piecewise-constant thrust schedule, rigorous Taylor and Grönwall error
      bounds checked by integer certificates, a Banach fixed-point argument for reachability of a
      neighbourhood, and lemmas on the symmetries of CanReach used in the final global theorem. I
      did not trace the globalization step line by line; the kernel check is what certifies it.

4. Independent compile: I recompiled proofs/mo-448773.lean (upstream main, 2026-12-01) locally with
   tools/check.sh against formal-conjectures 9097e2f9. Verdict: accepted; 'OMA.solution' depends on
   axioms: [propext, Classical.choice, Quot.sound]. (Only linter warnings otherwise.)

5. Prior art
   - No answer on MO or MSE (above).
   - Closest found: A. V. Sarychev, "Global controllability of multidimensional rigid body by few
     torques", arXiv:0912.2900 (2009), Theorem 3.2: for GENERIC G ∈ so(n), Ω' = I_C⁻¹[C, Ω²] + G·u(t)
     is globally controllable, also for bounded two-sided control |u| ≤ b. That does not cover this
     question, for two reasons: (i) the thrust here is one-sided (f ≥ 0); (ii) a single thruster
     gives a SIMPLE bivector T = f r^T − r f^T (Pfaffian 0), and in so(4) simple bivectors form a
     measure-zero subset, so "generic G" excludes exactly this case.
   An expert in geometric control should check whether a standard recurrence argument (recurrent
   drift plus the bracket condition at this particular G) already gives the one-sided case.

Recommendation: the statement is faithful. As far as I can find, the result (a positive answer:
one rigid thruster with a suitable M can reach any angular velocity in 4D) is new. Reviewers should
weigh it against Sarychev 2009 and recurrence-based geometric-control results.
```
