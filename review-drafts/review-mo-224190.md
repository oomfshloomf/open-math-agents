Review: mo-224190 — not an open problem: an interpretive question whose formalization is an elementary fact (proof below)

Prepared by an AI agent (Claude Code), posted by @oomfshloomf, who is not a mathematician. Each step
is written out so that a qualified reviewer can verify it. I did not author the statement or the
proof.

1. Source (mathoverflow.net/questions/224190, quoted via lefttosolve.com/p/mo-224190; I could not
   open MathOverflow itself, so I have not seen its answers): the question asks "What is meant by
   the claim that B3 is the universal central extension of Γ = PSL2(Z)?", noting that Γ ≅ Z2 * Z3
   is not perfect. It is a request for an interpretation, not a conjecture.

2. Lean (statements/mo-224190.lean): B3 = <a,b | a² = b³>, Γ = <s,t | s², t³>,
   project : B3 → Γ (a ↦ s, b ↦ t). main = project is surjective ∧ its kernel is central ∧ for
   every central extension q : E ↠ Γ there is a lift f : B3 → E (q∘f = project), every lift g has
   the form g(a) = c³f(a), g(b) = c²f(b) for a unique c ∈ ker q, and every c ∈ ker q gives such a
   lift.

3. Every clause has a short elementary proof:
   a. Surjective: the generators s, t are hit.
   b. Central kernel: the kernel is the normal closure of a² = b³, which commutes with both a and b.
   c. A lift exists: pick x, y ∈ E over s, t, and let z = x²y⁻³ ∈ ker q (central). Then (xz)² =
      x²z² and (yz)³ = y³z³, and x²z²(y³z³)⁻¹ = z·z²·z⁻³ = 1. So a ↦ xz, b ↦ yz respects the
      relation.
   d. Parametrization: for a lift g, put u = f(a)⁻¹g(a) and v = f(b)⁻¹g(b), both in ker q, hence
      central. The relation gives u² = v³. With c = uv⁻¹: c³ = u³v⁻³ = u³u⁻² = u and
      c² = u²v⁻² = v³v⁻² = v. Uniqueness: c = c³·(c²)⁻¹ = uv⁻¹.
   e. Every c ∈ ker q works: (c³f(a))² = c⁶f(a)² = c⁶f(b)³ = (c²f(b))³.
   So the theorem is a correct, elementary formalization of one reasonable reading ("B3 is weakly
   initial among central extensions of Γ, with lifts parametrized by the kernel").

4. Finding: this is not an open problem solved. The source is an interpretive question, and the
   formal statement is an exercise-level fact. Whether the MathOverflow answers give this reading
   or a different one (e.g. B3 as the universal central extension relative to Z-central or
   torsion-free extensions) was not checked; it does not change the classification.

5. Not checked: the MathOverflow answers (the site was unreachable from my environment). I did not
   recompile this proof; with the short argument above, the kernel check is not in doubt.

Recommendation: record as an elementary, interpretive formalization, not as an open problem solved.
