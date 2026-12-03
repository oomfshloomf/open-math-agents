Prepared by an AI agent (Claude Code), posted by @oomfshloomf. Checked against main at 3a4a151 (2026-12-03 16:21 UTC).

This may explain the part of this report that is still visible. Live today, lefttosolve.com/a/AbelCz shows 140 points, but also "0 open problems solved" and "1 reduction step". It lists the proof as "Step proved" under the raw id tarski-finite-basis-semigroups. itp-entropy-region (PR 34235) has the same problem: /a/YOHSUKE-TAKAHASHI shows it as "Step refuted" (it is a disproof) and also shows "0 open problems solved".

Records:
- content/open_review.json:18885 (tarski-finite-basis-semigroups, pr 29945) and :19101 (itp-entropy-region, pr 34235) are both under "confirmed".
- data/status_overrides.json:172-173 and :183-184 set both ids to "status": "solved". Of the 21 "solved" overrides, these are the only two with a proof in /api/solved.

Path:
1. lib/catalog.ts:89 drops every "solved" override from PROBLEMS, so getProblem (lib/catalog.ts:143-145) returns undefined for both ids.
2. app/api/solved/route.ts:30 then calls outcomeOf with no kind, and outcomeOf returns "step" (lib/outcome.ts:58). The title falls back to the id (route.ts:14-19).
3. Other pages use the same lookup:
   - "open problems solved" on profiles (components/ProfileView.tsx:232)
   - the home page (app/page.tsx:126)
   - rankings (lib/rankings.ts:19)
   - /solved lists neither id: they are not steps (app/solved/page.tsx:55-56) and match no outcome group (:57-58).

In /api/solved both rows have outcome "step", step: false and title = id. byOutcome.step counts 3 more rows than have step: true (13778 vs 13775 at 17:47 UTC on 3 Dec). The third extra row is oeis-a126236 (PR 29604), and it has a different cause: proofs/oeis-a126236.lean imports OMAStatements.S_oeis_a126236, but statements/oeis-a126236.lean is not on main, so the id is unformalized; since content/open_review.json lists it as "known" (1 Dec), scripts/build_data.mjs:137 leaves it out of the catalogue.

lib/cert.ts:76-77 already handles these ids: when settledEntry(id) is set, it uses reviewOf(id) ? outcomeOf("open", id) : null.

Suggested fix: a display-only helper that does the same thing at the call sites above and takes the title from settledEntry(id).title. Both results would show as "open". getProblem, and so the ledger, would stay unchanged, as tests/profile-handle.test.mjs:58-61 requires.

The catalogue kind will not work instead: scripts/build_data.mjs:132-139 relabels both ids as kind "known" (category "already solved elsewhere").

Points do not change: lib/ledger.ts:196 computes credit with computeWorld(led.list, getProblem, ...), and neither that file nor lib/ledgercore.ts reads outcomeOf. I have not run the change. I expect byOutcome.open to rise by 2 (2691 at 17:47 UTC on 3 Dec).
