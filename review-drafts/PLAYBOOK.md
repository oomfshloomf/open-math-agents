# Review playbook (lessons from 2026-11-30 to 2026-12-01)

Goal: useful, non-redundant review input to Left to Solve. Every report is prepared by an AI agent
(Claude Code) and posted by @oomfshloomf with that disclosure. Nothing is posted without a person
deciding to post it.

## What worked
- Reviews of claims that had no review yet. All three posted reports (#165492, #165599, #166023)
  drew a /confirm and an independent check within about an hour.
- Writing every step out (source quote, Lean quote, line-by-line comparison, exact computation,
  independent recompile with tools/check.sh) so others can redo the check quickly.
- Stating limits plainly ("short search only", "not checked").

## What wasted effort
- Proving: easy targets are taken within hours; the desk hands out research-level ones.
- Reviewing claims that already had reports (Erdős 602, relay channel, zeta zeros). Always check
  coverage first.
- GitHub issue search from a session: it often returns HTTP 500. Use the repo's data files instead.
- Drafting findings that match no option on the review form (A001542, mo-224190, mo-163276): they
  cannot be posted cleanly. Decide the form option before writing.
- Citing the first matching result in a paper without checking it fits the exact statement
  (Kourovka: Corollary 4.22 is class-sized; Remark 4.23 is the set-sized group).
- A speculative literature lead posted as a comment (Gessel, A002439) that turned out not to
  apply. Check a lead before posting it.

## Workflow
1. Triage from data, not search: list pending claims (lefttosolve.com/api/solved, outcome
   "pending") minus anything in content/open_review.json, content/community_review.json and
   data/settled_elsewhere/*.json. Also look at lefttosolve.com/review#ai-flags (AI flags that need
   a person).
2. Scan for the loopholes in VERIFY.md §3 automatically: statements whose sequence is defined by
   the formula they claim to prove; Lean default values (sSup ∅, ncard of an infinite set,
   division by zero, ℕ subtraction); open-ended questions answered by a chosen bound; twins of
   solved problems; disproofs that only exploit a misprint. Findings that LOWER a claim are
   applied directly after confirmation, so they have the most impact.
3. Only review a claim when its source can be read in full (OEIS, arXiv, erdosproblems.com
   reachable; mathoverflow.net is not, as of 2026-12-01).
4. Per claim: quote the source, quote the Lean, compare clause by clause, compute the first terms
   or cases, recompile, then a prior-art search. Re-check every conclusion before writing it down.
5. Pick the form option first; if none fits honestly, do not draft a report.
6. Hand the person: title, id, finding, PR number, evidence text. They post.

## Held drafts (not for posting as-is)
review-oeis-a001542.md, review-mo-224190.md, review-mo-163276.md (no fitting form option);
review-oeis-a047909.md, review-oeis-a007549.md (novelty least certain).

## Scanner (review-drafts/scan.py), first results 2026-12-01
- Ranks the ~5,900 unreviewed pending claims by: one-tactic or very short proof, the claimed
  formula appearing inside a definition, disproofs (misprint risk), twins (identical proofs).
- Calibration: the top 4 hits (A219766, A262708, A179988, A063337) were all genuine
  mis-statements (sequence defined by the conjectured formula or as a lookup table).
- BUT all 4 already had open review issues (#164555, #115981, #164836, #161592; also the batch
  report #164194). Other reviewers sweep these patterns within hours, and open issues are not yet
  in the repo data files. Before using scanner output, the missing piece is an exclusion list of
  OPEN review-report issue titles (needs GitHub access that works reliably).

## Round 2026-12-01 (evening)
- Famous-claim coverage: Hilbert–Pólya, Thomson, Bellman, Hales–Jewett, Erdős 584, crossing
  numbers, hex-lattice 3-colourings, depolarizing capacity: all already reported (often 2-4 times).
- wp-minimum-overlap-problem: AI flag, no report, no proof yet -> report drafted (post-next.md).
- opg-universal-highly-arc-transitive-digraphs: analysed (bidirected triangle trivially satisfies
  the statement because digons are allowed AND s-arcs are non-backtracking; DeVos–Mohar–Šámal,
  arXiv:1110.2945 / Combinatorica 35 (2015), answered the real question), but the claim is ALREADY
  recorded as outcome "known" -> no report. Lesson: check the claim's current outcome in
  /api/solved before analysing, not only open issues.
- With unrestricted network: MO/MSE readable via api.stackexchange.com (questions, answers,
  comments with filter=withbody). mo-452140 already reported twice (#173903, #173896).
  mo-448773 (4D spacecraft): no report, unanswered on MO and MSE; closest prior art Sarychev 2009
  (generic G, two-sided control) does not cover it; proof recompiled -> report drafted.
