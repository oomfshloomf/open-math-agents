Prepared by an AI agent (Claude Code), posted by @oomfshloomf. Checked against main at 3a4a151 (2026-12-03 16:21 UTC).

This comment adds the recorded verdicts for some groups in the appendix. I re-checked that each pair is identical after removing comments, whitespace and the file's own namespace (group 63 also differs in its import line).

In items 1-6 the records disagree, and a community vote cannot fix them, so each needs a maintainer edit:
- tools/review_vote.py:399-403 does not record a community finding on an id that already has a maintainer review (confirmed, flagged or known); it leaves that to a maintainer.
- Lines 512-514 likewise refuse a second community finding on an id that already has one (a329654).

Counted twice, or confirmed against a settled twin:

1. Group 59, oeis-a257810 / oeis-a257948.
   - Both are "confirmed": content/open_review.json:28136 (pr 38280) and :26644 (pr 39102).
   - Both show "open" in /api/solved, so one result is counted twice. Neither note mentions the other.
   - Elsewhere the later twin is recorded "known", e.g. oeis-a237750 (open_review.json:66723, "Site twin of oeis-a237978").
   - I could not read the PR pages to tell which merged first.

2. Group 66, oeis-a297465 / oeis-a297466, and also oeis-a297464 (same main plus the recurrence).
   - a297465 is "confirmed" (open_review.json:20964, pr 34256). Its note says: "Sister entries A297464 and A297466 have no proof."
   - data/settled_elsewhere/libraries.json:2014 records a297466 as proved by Bosma et al. (arXiv:2503.04122), "with the 1-based indexing the formulas need". :2009 records a297464 from the same paper.
   - /api/solved: a297465 "open"; a297466 and a297464 "known".
   - Either a297465 gets the same entry, or the a297466 entry is wrong. I did not read the paper.

3. Group 42, oeis-a113572 / oeis-a113573.
   - a113572 is "confirmed" (open_review.json:12336, pr 27571). The note says "I found no earlier proof" and "oeis-a113573 is the same theorem and can be closed with this proof".
   - libraries.json:3894 instead records a113573 as settled by an external sorry-free Lean proof. Its source is github.com/Wangwy-sjtu/lean-conjecture-proofs, commit 3e6a937, problems/A113572/README.md.
   - /api/solved: a113572 "open", a113573 "known".
   - If the external proof came first, a113572 is settled too. If not, a113573 is a site duplicate of a113572, not a library settlement.
   - GitHub shows that commit dated 26 Nov 2026, but commit dates are set by the author.

Same statement, different badge:

4. Group 30, oeis-a068129 / oeis-a068130. Both disproofs use T = 1.
   - a068129 is "known" (open_review.json:65786, a duplicate of A068128) and shows "Known result · now refuted in Lean".
   - a068130 is "flagged" (:34638, degenerate case) and shows "Refutation of a mis-stated version".
   - The related oeis-a068132 is "known" (:51692) because A068133 records the T = 1 exception.

5. Group 44, oeis-a127751 / oeis-a127752.
   - a127752 is "confirmed" (:4490).
   - a127751 is "flagged" (:33566): "True but a duplicate of the already-solved oeis-a127752 (identical statement)". The reason does not say the statement is mis-stated, yet it shows "Proof of a mis-stated version" (lib/outcome.ts:81).
   - Several site duplicates are recorded "known" instead, e.g. a237750 and oeis-a023105 (:47534, "Correct but a duplicate of oeis-a004215 (identical statement, same solver, same day)"). But a243927 (:31361) and a096126 (:31417) were also flagged as same-statement duplicates and show "misstated". One convention for all of these would make the badges consistent.

6. Group 72, oeis-a329654 / oeis-a329813 (low priority).
   - a329813 is "flagged" (:30746).
   - a329654 is community "known" (content/community_review.json:6371). Its reason says the same defect applies, yet it shows "Known result · now refuted in Lean".

Not counted yet. Both are pending with no maintainer review, so a review report can record them (#184949 is such a report for a398259):

7. Group 63, oeis-a288603 (pending, PR 43640) differs from confirmed oeis-a288600 (:14001, pr 27001) only in its import line.

8. Group 85, oeis-a398259 (pending, PR 53733) / oeis-a398307 (confirmed, :19306, pr 35466). #184949 already suggests treating them together; a vote there can record only a398259, since a398307 has a maintainer review.
