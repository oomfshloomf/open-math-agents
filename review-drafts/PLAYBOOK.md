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

## Bookkeeper checklist (from the 2026-12-02 study; run every item before handing over a report)
- GATE 1. The id is the exact, case-sensitive catalogue id from lefttosolve.com/p/<id>: not a URL, not a .R<n>.H<k> step id, not several ids (#164419, #164194, #170197).
- GATE 2. Pull main and /api/solved fresh. The outcome is 'pending' (for a 'genuinely new' check, proofs/<id>.lean must also be on main and the submitter must not be us). Any other outcome means no report, unless it is a deliberate maintainer-route report (playbook: opg-universal-highly-arc-transitive-digraphs was already 'known').
- GATE 3. The id is absent from open_review.json confirmed/flagged/known, community_review.json flagged/known/checked, data/settled_elsewhere/*.json, data/settled_elsewhere.json and data/elsewhere_cleared.json. If it is in elsewhere_cleared.json, the evidence must differ from the rejected claim.
- GATE 4. No issue, open or closed, labelled or not, names the id in its title or body. Check via the GitHub web issue search (WebFetch), not the search API (this session was not granted API access to the repo). Repeat shortly before posting. An error means unknown, which means wait.
- GATE 5. The form option is chosen before writing, and the Finding is exactly one of the dropdown strings, picked by hand in the form. No reduction-step findings, and nothing outside the form's options (#162857).
- FIDELITY 6. Map every quantifier, conjunct, hypothesis, type/universe (class vs Type), index or offset, and part number in `main` to a quoted source sentence. An unmapped clause means no 'settled elsewhere' and no 'genuinely new' (#165492 Cor 4.22 vs Rem 4.23; #138414; #120132; #114071).
- FIDELITY 7. Read the whole source as it is now: question edits (SE /revisions), comments, retractions, the latest arXiv or Kourovka version (#175536, #170158, Kourovka v46 vs v50).
- FIDELITY 8. Recompute every cited counterexample, formula or first terms from the LEAN definitions, not the paper's formula. Translate Mathlib conventions first: sSup ∅ = 0, ncard of an infinite set = 0, ℕ subtraction, x/0 = 0, tan(π/2) = 0, ⊔/⊓ on topologies, → and ↔ precedence (#114093, #169950, #161896, mo-163276).
- DATES 9. Compare the source's date (SE creation_date, arXiv version date, repo commit date) with the PR's opened and merged times from GitHub, not with solved.json created_at. Twins: the earlier MERGE keeps its status (#166763, #115677).
- PRIOR ART 10. The source is independent of this site (no PR, no fork of this repo, no gist importing OMAStatements) and checkable (not an off-GitHub module, a heuristic note, an uncertified Zenodo PDF or an unrefereed AI preprint) (#115443; elsewhere_cleared 6 + 7 of 25).
- PRIOR ART 11. For 'genuinely new': search the source page's comments, later versions, the author's talks and repos, a GitHub code search before the PR date, and Mathlib. State the search scope in the report (#144591, #143967, #118786, #160252).
- OPTION 12. The `polarity` in /api/solved matches what `main` asserts (#163893). Before calling something a loophole or degenerate case, test non-degenerate parameters (#179255, #111276). A refuted typo in a faithful source is not a loophole (#129615), and a build fault is not a mis-statement (#120885).
- FORMAT 13. The title starts exactly 'Review: <id> — '. The body is made with the form (headings '### Problem or step id', '### Finding', '### Evidence').
- FORMAT 14. Evidence: a one-line disclosure of about 100 characters first. The decisive finding and the primary https source (the FIRST URL) within the first ~900 characters. The PR link in the Evidence. At most 6 https URLs, each followed by a space or newline, never by . , : ; ). Parentheses in URLs encoded as %28/%29. No ASCII < or > (use ≤ ≥ or words). Lean quoted inline, not in fences. No '###' lines. Never '(AI reviewer' or 'Night audit'.
- FORMAT 15. If the id already has a maintainer verdict, the bot will not record a vote: say in line 2 that the report is for a maintainer to decide. Do NOT pre-write any credit line; maintainers decide credit.
- VOTES 16. No line we write, even quoted or inside a code fence, starts with /confirm or /object.
- AFTER 17. Add a ledger row. Make no edits to the id, Finding or Evidence once anyone has voted (comment instead; close the issue to withdraw). After a 5xx while posting, search for the exact title before trying again. At most one follow-up comment per issue, and only with a new decisive fact.
- VERIFY 18. A separate agent with fresh context re-checks the decisive claim and tries to refute it before handover (the person posting cannot vet the mathematics; lowering findings take effect at once).
- PACE 19. Weekly posting budget of a few items; after any /object on our reports, pause that lane until it is understood.

## Corrections and policy (study + critic)
- Confirmations: on our issues only @hermitokatt counted at first; @jswiergo's /confirm starts counting about 2026-12-03 06:00 UTC (first merged PR must be ≥ 3 days old). No re-posting needed.
- The garbled Finding text {"The result is genuinely new" => ...} is still classified correctly by tools/review_vote.py (cosmetic form bug only).
- Reports on ids with a maintainer verdict (open_review.json) are refused by the vote bot. wp-minimum-overlap-problem: do not post (agrees with an AI flag on a statement with no proof).
- Disproofs are mis-stated far more often than proofs (35.3% vs 5.6% counting only non-AI, non-Night-review verdicts). Do not rank submitters by defect rates built on unchecked AI flags.
- Do not hunt 'genuinely new' checks; file one only when already fully done on a notable pending claim. Raise the evidence bar for lowering findings.
- Highest-value niche: contested ids with conflicting reports (one 'new', one 'mis-stated'/'loophole'); a decisive, independent analysis settles which wins.
- Never describe an AI-prepared check as a person's check; keep the disclosure first in Evidence; do not chase credit.
- Recorder: first 1,200 chars of Evidence kept; ASCII < and > deleted; URLs keep trailing .,:; (117 broken links in 103 of 609 records); only the first 6 URLs kept, the first becomes the 'source'.

## Round 1 results (2026-12-03)
- Maintainers independently recorded Kourovka.1.35c as known and mo-448773 as confirmed (both 2026-12-02), agreeing with our reports; votes on those issues are no longer tallied.
- #165599 and #166023 have two /confirm lines but the bot says "no accepted proof on main" (exists_on_main API-error bug, already reported as #184966). Nothing to do.
- Our mo-448773 reason (ii) was wrong ("generic G excludes simple bivectors": an open dense set can contain a measure-zero set). ssepic caught it; correction drafted. Lesson: "generic" means open dense, not "everything except a null set".
- Contested ids: a001542 -> statement faithful (comment drafted for #172812 with maintainer precedent); a007549 -> mis-stated report is right (Kurkov half omitted), no comment (not decisive); mo-224190 -> already maintainer-flagged, no comment.
- Infra issue drafted (trailing URL punctuation, deleted < >, YAML option 5) after a verifier pass.

## Disproof screen (2026-12-03)
- 1,142 untouched pending disproofs; 40 quick-screened; 4 shortlisted. 3 of 4 already reported by Orpheon on 12-02 (#184183 a269400, #183285 a100665, #183295 a128608): our suspicion was right each time, but another reviewer sweeps the same lane a day ahead.
- mo-336037: settled elsewhere (2019 MO comment 839661, accepted by the asker); no issue; final independent check passed -> review-mo-336037.md ready to post.
- Runners-up worth a later look (unverified): oeis-a082235 (sister-entry comment), Kimberling wrong-constant family (a288316, a288928, a287184), entries refuted by their own listed data (a065105, a092967, a283431, a290347), a105412 (degenerate m=2).

## Lane check (2026-12-03 evening)
- All 9 disproof-screen runners-up were already reported on 12-02 (mostly by Orpheon). The untouched-disproof lane is swept about a day ahead of us: do not mine it further without a fresh coverage check first.
- Posted today: #187018 (mo-336037, settled elsewhere), correction on #175651 (reason ii withdrawn), comment on #172812 (a001542 precedent), infra bug issue (URL punctuation / < > / YAML option).
- Next lane: record-consistency (same statement with contradictory verdicts; data files overriding verdicts; headline results shown as 'step'). Workflow 'records-consistency' started.
