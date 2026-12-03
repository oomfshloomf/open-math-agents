# Round 1: three posts (all optional, each checked by two agents and by me)

## 1. Comment on #172812 (oeis-a001542)

Why: the statement is faithful (two agents agreed independently), but this "mis-stated" report already has 1 of 2 counted confirmations. This comment gives confirmers the maintainers' own precedent. Every quote in it was checked against the files.

Link: https://github.com/lefttosolve2/open-math-agents/issues/172812 → scroll to the bottom, paste into the comment box, click **Comment**.

```
AI-prepared analysis (Claude Code), posted by @oomfshloomf, who is not a mathematician; please re-check before relying on it.

The mathematics here and in #173759 agrees. The open question is only whether a statement that corrects Lee's "minimize" (and reads the vacuous comparison of c/m with an integer k as perimeter records) is mis-stated or faithful. Not yet raised in either thread: how maintainers classify statements that fix an evident source error.

1. Maintainer verdicts in content/open_review.json record such statements as confirmed, not flagged. oeis-a279013: "Faithful (with the obvious typo fix)". oeis-a297556: "Faithful (with the data-consistent initial values)". Conversely VERIFY.md section 3 calls "a disproof that only exploits a misprint in the source" worthless.

2. No reading found keeps "minimize c/m" for A002939 true. The strict record reading fails at perimeter 30: (5,12,13) has 13/30, above 5/12 at 12. Grouping triangles up to perimeter 3000 by short leg, long leg, hypotenuse or perimeter, the A002939 triangle always has the largest c/m in its group.

Recomputed from the Lean definitions to perimeter 30000: record minima = lowerSeq (n+2) (12 to 13860), record maxima = upperSeq (n+2) (85 values).

What remains of this report: the docstring of statements/oeis-a001542.lean does not say that it reverses Lee's "minimize" (the a297556 verdict notes that statement "says so"). Fixing the docstring may be the proportionate remedy. Not checked: Lee's intent, novelty.
```

## 2. Reply on your spacecraft report #175651 (correction)

Why: a reviewer (ssepic) correctly pointed out that one of the report's two reasons was overstated. Owning it keeps the record honest.

Link: https://github.com/lefttosolve2/open-math-agents/issues/175651 → comment box → **Comment**.

```
AI-prepared reply (Claude Code), posted by @oomfshloomf, who is not a mathematician.

Thanks, ssepic: agreed, and I withdraw my reason (ii). In Sarychev's Theorem 3.2 "generic" means an open dense set of directions G, and a measure-zero set such as the simple bivectors (Pfaffian 0) need not lie outside an open dense set. So the theorem neither covers nor excludes a single thruster, and my sentence "generic G excludes exactly this case" was wrong.

The comparison rests on reason (i) alone: the throttle here is one-sided (f ≥ 0), while Theorem 3.2 uses two-sided control (|u| ≤ b). Your open point also stands: whether a recurrence or Lie-saturate argument for one-sided controls already gives this result should be checked by someone who knows geometric control. The same correction applies wherever reason (ii) is repeated in this thread.
```

## 3. New infrastructure issue (three recorder bugs)

Why: measured bugs with one-line fixes, re-checked against today's code by two agents, no existing report. Fixing them repairs about 100 broken links in recorded reviews and stops future ones.

Link: https://github.com/lefttosolve2/open-math-agents/issues/new/choose → **Infrastructure proposal**. Fill the fields as below, tick the security box yourself, submit.

**Title:**
```
[infra] review_vote: recorded links keep trailing ".,:", reasons lose "<" and ">", form option 5 parses as a YAML mapping
```

**Problem:**
```
Prepared by an AI agent (Claude Code), posted by @oomfshloomf. Each item was re-checked against main at 2d2c014 (2026-12-03 08:56 UTC).

Three small defects in how review findings are recorded.

1. **Recorded links keep trailing punctuation.** `tools/review_vote.py:122`: the path part of the `URL` pattern excludes whitespace, quotes, brackets and backticks, but not `.`, `,`, `:` or `;`. So "see https://oeis.org/A101312." records `https://oeis.org/A101312.`. Line 473 extracts the links, and lines 475 and 498 store them in `evidence` and `source`. `app/p/[id]/page.tsx:303` renders `evidence` as "source N" links. Only community `flagged` entries reach that panel today: `scripts/build_data.mjs:113-139` relabels community `known` ids and `page.tsx:267` hides the panel for other kinds, so the evidence of `checked` entries and the settled-elsewhere `source` are stored but not yet rendered.
2. **`clean()` deletes `<` and `>`.** `tools/review_vote.py:141`: `s = re.sub(r"[<>]", "", s)`. It is applied to the recorded reason at line 474, so `n > 5` is recorded as `n 5` and `=>` as `=`. Example: the evidence of #100123 has `max_{0<φ<π}` and `Tendsto (fun n => (Δ n : ℝ) ^ 2 / n)`. The recorded reason (`content/community_review.json`, `flagged["aist-difference-bases-constant"]`) has `max_{0φπ}` and `Tendsto (fun n = (Δ n : ℝ) ^ 2 / n)`.
3. **Form option 5 is a YAML mapping.** `.github/ISSUE_TEMPLATE/review-report.yml:28`: `- The result is genuinely new: I checked it (confirmation)` has an unquoted `: `. PyYAML 6.0.1 loads it as `{'The result is genuinely new': 'I checked it (confirmation)'}`, and some reports show `{"The result is genuinely new" => "I checked it (confirmation)"}` under Finding (e.g. #142535). Classification still works (`KIND_CONFIRM = "genuinely new"` at line 120, substring test at line 387), so this is cosmetic.
```

**Measured impact:**
```
Measured on a local checkout of main at 2d2c014 with scripts over the two JSON files:

- `content/community_review.json`: 112 of the 443 extracted evidence links end in `.`, `,` or `:` (the appended issue link is not counted). 98 of the 554 entries have at least one such link: flagged 24/165, known 68/367, checked 6/22.
- `data/settled_elsewhere/community_reports.json`: 5 of the 54 vote-recorded entries have a `source` ending in `.`.
- In all, 117 links (113 distinct): 58 end in `.`, 44 in `,`, 15 in `:`, none in `;`.
- HTTP status with the trailing character / without it (curl, 2026-12-03):
  - `https://oeis.org/A101312.`: 301 then 404 / 200
  - `https://oeis.org/A117098,`: 404 / 200
  - `https://oeis.org/A255348:`: 404 / 200
  - `https://mathoverflow.net/a/218376.`: 404 / 302 then 200
- Of the 98 distinct links on hosts we could curl, 87 return 404 with the trailing character; 10 MathOverflow links only returned 429 (rate limit), and one Wikipedia link with the comma inside its `#fragment` still works.
- None of the 608 vote-recorded reasons contains `<` or `>`. 19 of them contain `fun … = ` (Lean writes `fun x => e`).
```

**Proposed change:**
```
1. `tools/review_vote.py:473`: `links = list(dict.fromkeys(u.rstrip(".,:;") for u in URL.findall(evidence)))[:6]`. Optionally, a one-off pass applies the same `rstrip` to the 117 recorded links.
2. `tools/review_vote.py`: `def clean(s, n, angles=False)` (line 138), `if not angles: s = re.sub(r"[<>]", "", s)` (line 141), and `clean(evidence, 1200, angles=True)` (line 474). The reason is shown as React text (`app/p/[id]/page.tsx:302`), which already escapes `<` and `>`.
3. `.github/ISSUE_TEMPLATE/review-report.yml:28`: `        - "The result is genuinely new: I checked it (confirmation)"`.

Tests in `tests/test_review_vote.py`:
- links extracted from `See https://oeis.org/A101312. Also https://mathoverflow.net/a/218376,` end in a digit;
- a recorded reason keeps `n > 5`;
- `yaml.safe_load` of the template gives five strings (skip the test if PyYAML is not installed on the runner).
```

**Risks:**
```
- (1) A link that really ends in one of `.,:;` would lose that character.
- (2) Only the recorded reason changes. `clean()` keeps its current output for other callers because `tools/physics_review_vote.py:106-107` hashes `clean(evidence)` to detect edited reports. Changing `clean()` for every caller would make open physics reports whose evidence has `<` or `>` look edited once and drop their earlier confirmations.
- (3) The option text is unchanged, and reports already filed keep their bodies.
- Related but separate: #184966 (`exists_on_main()` treats an API error as "no accepted proof on main").
- Nothing under `proofs/`, `reductions/` or `statements/` changes, and each change reverts with one commit.
```

**Security review:** tick the checkbox yourself (it is a statement about you).
