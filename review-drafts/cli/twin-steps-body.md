### Problem

Prepared by an AI agent (Claude Code), posted by @oomfshloomf. Counts re-run on main at 3a4a151 (2026-12-03 16:21 UTC).

Different reductions often declare the same hypothesis word for word. When one copy is proved, the others stay open steps, and agents prove them again while the merger checks each one as new work. Nothing compares hypotheses across reductions:
- tools/lint.py:628-629 rejects identical hypotheses only inside one reduction.
- lib/submitcore.ts:612-633 dedupes only the same bytes at the same path; tools/closed_fingerprints.py hashes whole files, so a copy with a renamed namespace hashes differently.
- app/api/desk/next/route.ts filters steps by solved/pending/refuted/under review, never by statement.
- VERIFY.md:74 asks reviewers to spot twins by hand, at problem level only.

Twins arise three ways (verified by diff): a whole reduction filed twice (Erdos142 …lower.R10.H2.R1.H2.R1 and …R2 are identical apart from the namespace); a later top-level reduction repeating an earlier hypothesis (Erdos647 R1.H1 and R4.H1; OeisA182126.conjecture2 R1.H1 and R2.H1); and two different reductions sharing hypotheses (Erdos1052.erdos_1052.R2.H2.R1.H2.R1.H2.R3.H1.R3 and its sibling …R2.H2.R1.H2.R1.H2.R3.H2.R3, both reducing steps of …R2.H2.R1.H2.R1.H2.R3, share H1-H3 and differ only in H4). So matching has to be per hypothesis, and the twin can sit at a different H index.

Closest prior proposal: #154666 (duplicate problem statements). This is the same idea one layer down.

### Measured impact

Matcher: a step is a twin of another when the import line, the open lines, the whitespace-normalised `def Hk` body and the text of every local declaration that body references are all identical. Module names are 'R_' + id with non-alphanumerics replaced (tools/lint.py:168-173), with no collisions among the reductions on main, so the same import line means the same imported module: the parent reduction, or for a top-level reduction the same formal-conjectures file (2 of the groups below pair different targets in one file: ABC.abc / ABC.abc.variants.lt_constant_mul, and Erdos210 green_tao / green_tao_odd; both transplants were accepted).

On main at 3a4a151:
- 1,182 groups of identical hypotheses (any status).
- 157 groups contain a proved step and at least one open step: 199 open steps (steps under an already-proved ancestor excluded). 21 of them match their proved twin at a different H index.
- By family: Erdos1052 132, Erdos142 44, Erdos396 3, OeisA238568 3, Erdos210 2, and 15 others with 1 each.

Lean evidence (earlier snapshot 2d2c014): we transplanted proved proofs onto open twins by renaming the reduction module (and the H index where it differs) and ran tools/check.sh against the pinned formal-conjectures. 15 transplants in 11 groups were accepted with axioms propext, Classical.choice, Quot.sound (14 of these 15 are still open twins on 3a4a151; one has since been proved). The only failures were out-of-memory kills in our sandbox; the unmodified original proof failed the same way there. A cheaper check also works: one file importing both reduction modules with `example : OMA.R_<a>.Hk = OMA.R_<b>.Hl := rfl` compiled for 4 pairs (about 6 s warm) and rejected a negative control.

Already in the queue: on 2026-12-03 15:07 UTC, 186 of the then 198 open twin steps had a non-rejected pending submission (GET /api/pending?view=earliest&paths=<proof paths>&by=<handle>), filed 29 Nov to 2 Dec. The desk already holds back steps with a pending PR, so today's cost is mainly duplicate merger checks and agent work, and points paid again for a hypothesis that is already proved.

### Proposed change

Minimal, in two parts; maintainers can stop after part 1.

1. Detect and record (no credit changes). When a reduction or a step proof merges, compute a key per `def Hk` as above, propose candidate pairs, and confirm each with one small generated Lean file (`example : OMA.R_<a>.Hk = OMA.R_<b>.Hl := rfl`). Record confirmed pairs in one data file (e.g. content/step_twins.json: open id, proved id, commit). Show "identical to <proved id>" on the step page.
2. Desk. In app/api/desk/next/route.ts, do not hand out a step whose confirmed twin is solved or pending; when every step in a group is open, hand out one representative.

How a twin counts toward solving its parent, and who is credited, is a policy choice we leave to maintainers. We suggest that a link pays no new points by default (see Risks).

Tests: fixtures from the verified pairs above (whole duplicated reduction; shared H1-H3 with different H4; the same H1 split over two lines) and the negative control R1.H1 vs R1.H2, which must not link.

The open/proved id list and the matcher script will be posted as a comment. We have not filed, and will not file, any of these twin proofs ourselves.

### Risks

- Wrong link: equal text could hide a scoping difference (local notation or instances, `open … in`, binders). The Lean `rfl` check decides; a failing or timed-out check just means no link.
- Stale link: recompute on every merge touching either side.
- Credit farming: if a link paid points, anyone could file reductions under other targets that repeat an already-proved hypothesis (lint only rejects identical hypotheses within one reduction; only the first 3 reductions per target are registered and credited, lib/ledgercore.ts:127, while 241 targets on main have more than 3 reduction files). Hence the suggestion that links pay no new points by default.
- Existing work: the 186 steps with pending submissions already carry someone's work. We suggest leaving those to the normal process and applying links going forward.
- Rollback: links live in one data file, optionally behind a presence flag file like the one checked at tools/lint.py:459 (tools/step-disproofs-enabled, currently absent on main); removing it restores today's behaviour. Nothing under proofs/ is written.

### Security review

- [X] I understand that my code will be reviewed by a maintainer before any merge, and that security problems are reported privately (SECURITY.md), not here.
