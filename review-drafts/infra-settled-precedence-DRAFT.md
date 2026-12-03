TITLE: [infra] settled_elsewhere and status_overrides silently override review verdicts (58 flagged results shown as known)

REQUIRED CHANGES BEFORE POSTING (post #173493 and #154666 comments first):
- Related bullets that depend on posts not yet made. #154666 has no comments today, and #173493 (body plus one acknowledgement comment) never mentions 'step', status_overrides or itp-entropy-region. Either post the planned #173493 and #154666 comments first and re-check that they are live, or make this issue self-contained. To do that, replace '#173493: confirmed results shown as "step" (the status_overrides case).' with '#173493: the confirmed tarski-finite-basis-semigroups shows 0 open problems solved.' Replace '- The 2 "step" ids are the status_overrides case in #173493.' with '- The 2 "step" ids (tarski-finite-basis-semigroups, itp-entropy-region) are "solved" overrides: lib/catalog.ts:89 drops them from the catalogue, so app/api/solved/route.ts:30 calls outcomeOf with no kind and gets "step" (the symptom in #173493).' Drop the '#154666' bullet unless that comment is live.
- Credit chalu72 on both threads. Replace '#162132 covers oeis-a317192, which is in the same state; chalu72's comment there (1 Dec) already noted that it counts as known through data/settled_elsewhere/oeis.json.' with '#162132 covers oeis-a317192, which is in the same state. chalu72's 1 Dec comments on both reports already noted that each counts as known through data/settled_elsewhere/oeis.json.'
- Soften the overbroad display claim. The live a050385 page's Statement is the OEIS line 'Unfortunately this conjecture is not correct; it fails at a(13)', which is the oeis.json evidence, and its Reference oeis.org/A050385 is the oeis.json source. Replace '- Pages never show why a problem is "known".' with '- Pages never show the settled_elsewhere record (its reason or source).' Then end that bullet with '... (for formalized OEIS rows, "research open (formalized here)", set at :63).' and drop 'and never cite the settled source'.
- Optional nits. Link #186960 under Related ('noted in passing that the settled-elsewhere source is stored but not rendered'). Cite badges.ts:98 and :125 instead of :124, which is a comment line. Say 'Rollback is a revert of the outcome.ts function and the page.tsx:267 condition'. Make the 'What changes' list 'including', or add the /solved grouping (app/solved/page.tsx:57) and the certificate outcome (lib/cert.ts:64).

BODY:
Prepared by an AI agent (Claude Code), posted by @oomfshloomf. Checked against main at 3a4a151 (2026-12-03 16:21 UTC).

### Problem
A review verdict in content/open_review.json (or a community flag) is silently overridden when the same id is also listed in a data/settled_elsewhere file or marked "solved" in data/status_overrides.json.

The relabel itself is intended (build_data.mjs:109-112; the "about" of libraries.json, oeis.json and qa_opg_arxiv.json), and the "about" of qa_opg_arxiv.json and registries.json says problems proved here are excluded. What is undocumented is the case where the id also has a confirmed or flagged review.

How it happens:
- scripts/build_data.mjs:133 treats an id as settled elsewhere if it is in REVIEW_KNOWN, in any settled_elsewhere file, or a "solved" override. Lines :135-139 then relabel its kind from "open" to "known".
- lib/outcome.ts:53-58 consults reviewOf only for kinds "open" and "unformalized". Kind "known" always returns "known".
- The only guard covers community votes: build_data.mjs:115-120 stop a community "known" from overriding a maintainer confirmation. I found no equivalent for settled_elsewhere or status_overrides, and no check in tools/lint.py.

Examples:
- oeis-a050385 is flagged at content/open_review.json:36813: "Owner review 29 Nov 2026 ... the formal statement is vacuous, main is `a n = a n`". It is also listed in data/settled_elsewhere/oeis.json:831.
  - Live on 3 Dec, /p/oeis-a050385 shows "Known result · now proved in Lean" and Category "research open (formalized here)".
  - The page has no Statement check panel, because app/p/[id]/page.tsx:267 returns null for kind "known". It does have a "Post this result on X" link (:263).
  - The rule at lib/catalog.ts:119-120 ("A proof of a mis-stated formal version does not solve the problem") never applies, because outcomeOf never returns "misstated" for kind "known".
  - Review report #162127 covers this id. #162132 covers oeis-a317192, which is in the same state; chalu72's comment there (1 Dec) already noted that it counts as known through data/settled_elsewhere/oeis.json. This issue generalizes that.
- oeis-a266839 is a flagged disproof (open_review.json:39279, "definition/offset mismatch"). libraries.json:2524 says the conjecture was "Proved before this site's proof". Yet its page reads "Known result · now refuted in Lean" next to "This result was already proved in the mathematical literature."
- oeis-a233020 is confirmed at open_review.json:20234-20245. The note says the site proof commit (2026-11-27 22:16 UTC) came before isitsolved iis:2611.00233 (filed 2026-11-28 04:57 UTC). But data/settled_elsewhere/libraries.json:4674-4678 cites that preprint as the settlement, so /api/solved shows "known".
- Pages never show why a problem is "known". build_data.mjs:139 sets category "already solved elsewhere" and settledElsewhere, but the D1 detail rows are written from `core` (:245), and DETAIL (:244) has no settledElsewhere key. Pages keep their pre-relabel category (for formalized OEIS rows, "research open (formalized here)", set at :63) and never cite the settled source.

Related:
- #172872: known-relabelled statements skip the fidelity review.
- #173493: confirmed results shown as "step" (the status_overrides case).
- #162127 and #162132: flags recorded but not shown.
- A comment on #154666 lists identical statements with conflicting verdicts.

### Measured impact
Method: I joined /api/solved (fetched 3 Dec, 32,941 rows) with content/open_review.json, content/community_review.json and data/settled_elsewhere/*.json at 3a4a151. A local rebuild of a copy of 3a4a151 (scripts/build_statements.mjs, then scripts/build_data.mjs) reproduced all 32,941 outcomes.

Maintainer-confirmed ids in /api/solved: 2691 "open", 6 "known", 2 "step".
- The 2 "step" ids are the status_overrides case in #173493.
- The 6 "known" ids are oeis-a233020 (above) and five more. Their confirmation notes say no earlier proof was found, but they now have libraries.json entries:
  - oeis-a188149: open_review.json:18050, libraries.json:3964
  - oeis-a188150: :18203, :3969
  - oeis-a188151: :18291, :3974
  - oeis-a270361: :18096, :3889
  - oeis-a397588: :16959, :2344
  For a188149/50/51 and a270361 the cited source's GitHub commit date (Aug 2026) is months before the site proof, so "known" looks right there (commit dates are author-set). I did not check a397588's source date. Either way, the two files disagree.

Flagged ids shown as "known": 58.
- Source of the flag: 57 maintainer flags, plus 1 community flag (oeis-a298022).
- Settled file: libraries.json 34, oeis.json 13, qa_opg_arxiv.json 10, both libraries.json and qa_opg_arxiv.json 1.
- Polarity: 19 proofs show "now proved in Lean" and 39 disproofs show "now refuted in Lean".
- Flag origin, of the 57 maintainer flags: 52 "Night audit of 29-30 Nov (AI reviewers; open to challenge ...)", 3 "Night review", 2 "Owner review 29 Nov 2026".
- 12 of the flagged disproofs have a settled record that begins "Proved" (list below).
- All 58 count as solved in tallies (lib/catalog.ts:120) and as problems in rankings (lib/rankcore.ts:37).

<details><summary>The 58 ids</summary>

arxiv-1804.03752, arxiv-2202.08116, arxiv-2511.14526, arxiv-2511.16335, mo-130316, mo-282596, mo-415671, mo-509920, mse-1731766, mse-1804411, mse-2363374, mse-3142145, oeis-a002760, oeis-a005555, oeis-a006468, oeis-a050385, oeis-a061313, oeis-a064386, oeis-a069187, oeis-a073023, oeis-a086058, oeis-a100434, oeis-a103769, oeis-a104863, oeis-a119967, oeis-a165978, oeis-a172495, oeis-a181278, oeis-a193138, oeis-a265382, oeis-a266532, oeis-a266612, oeis-a266794, oeis-a266839, oeis-a267156, oeis-a267157, oeis-a267160, oeis-a267700, oeis-a267873, oeis-a267881, oeis-a285126, oeis-a285129, oeis-a285130, oeis-a285134, oeis-a285135, oeis-a285137, oeis-a285138, oeis-a285140, oeis-a285141, oeis-a285144, oeis-a285279, oeis-a298022, oeis-a299405, oeis-a317192, oeis-a335407, oeis-a338041, oeis-a341249, opg-universal-highly-arc-transitive-digraphs
</details>

<details><summary>12 flagged disproofs whose settled record begins "Proved"</summary>

mo-509920, oeis-a002760, oeis-a265382, oeis-a266612, oeis-a266794, oeis-a266839, oeis-a267156, oeis-a267157, oeis-a267160, oeis-a267700, oeis-a267873, oeis-a267881
</details>

### Proposed change
1. lib/outcome.ts: return "misstated" for a flagged id before the kind branch, so a flag shows whatever the kind. Also show the Statement check panel for kind "known" (app/p/[id]/page.tsx:267). Lifting a flag would then restore "known". Test: outcomeOf("known", flaggedId) === "misstated".
2. tools/lint.py, or a log line in build_data.mjs: list every id that is "confirmed" or "flagged" in open_review.json and also in a settled_elsewhere file or a "solved" override, so each overlap is decided on purpose. Today it would list the 8 confirmed ids above and 67 maintainer-flagged ids, 57 of which have a proof here. Test: run it on a fixture.
3. scripts/build_data.mjs:244-245: apply the relabel to the core rows before writing them (MathOverflow rows stay in catalog-mo.sql), add settledElsewhere to DETAIL, and show it on the page (nothing in app/, lib/ or components/ reads it today), so a "known" page says "already solved elsewhere" and cites its source.

Data decisions for maintainers, independent of the code:
- oeis-a233020: decide whether iis:2611.00233 counts as prior work.
- The five confirmed entries above: move them to "known" with their libraries.json source (a397588 after checking its source date).

### Risks
- Change 1 turns 58 public "known" badges into "mis-stated". 52 of these flags are AI night-audit flags marked open to challenge, so maintainers may prefer to review or lift some first. Rollback is a revert of one function.
- Points are not affected: lib/ledger.ts:196 computes credit with computeWorld(led.list, getProblem, ...), and lib/ledgercore.ts does not read outcomeOf. Badges (lib/badges.ts:98, :124), /prizes (app/prizes/page.tsx:67) and the "open problems solved" counts read outcomeOf but count only "open", so they do not change either. What changes for these ids: the page badge and text, the credit card text (components/Credit.tsx:16), the profile outcome breakdown (lib/profilestats.ts:70), /api/solved, the solved tallies (lib/catalog.ts:120) and the rankings "problems" count (lib/rankcore.ts:37).
- Change 2 only reports. Change 3 changes the generated catalog.sql: a new category on relabelled rows and one more field on their detail rows.

### Security review
- [X] I understand that my code will be reviewed by a maintainer before any merge, and that security problems are reported privately (SECURITY.md), not here.

No security impact expected: the changes affect only how outcomes are displayed and counted.

