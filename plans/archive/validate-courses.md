# Automated Course Integrity & Quiz-Parity Validator (`bin/validate-courses.py`)

**Origin:** Dec 30, 2026 — GitHub Issue [#22](https://github.com/GCherry/teach/issues/22) (Weekly Multi-Repo Retro 2026-11-22 → 2026-11-29, Finding 2, `Bucket 1: Automated Check`)

Implement a zero-dependency Python stdlib validator ([`bin/validate-courses.py`](../../bin/validate-courses.py)) with unit tests in `tests/` and wire it into [`.github/workflows/deploy-pages.yml`](../../.github/workflows/deploy-pages.yml) to catch broken local `href`/`src` links and `#fragment` anchors, skewed quiz options, clustered correct-answer indices, non-empty `<select>` defaults, and `plans/` archival or index drift on every pull request and push to `main`.

## For Future Agents

The plan file is the source of truth — a chat summary is not a handoff. Last
step of every agent, including subagents: mark checkboxes `- [x]`; set phase
status; write **Phase Summary**; record **Verification Plan** results. When all
phases are done, fill **Final Recap** and **Deployment Plan**, then archive this
file per the real-work skill (Section 3).

**Repo:** `GCherry/teach` (`/home/antigravity/GCherry/teach`) — read [`AGENTS.md`](../../AGENTS.md) and [`docs/agents/project-profile.md`](../../docs/agents/project-profile.md) before building or testing.

**Branch:** `feature/validate-courses` off `origin/main` (`8b9a06c`).

**Domain docs:** [`GLOSSARY.md`](../../GLOSSARY.md), [`docs/agents/issue-tracker.md`](../../docs/agents/issue-tracker.md), [`docs/agents/project-profile.md`](../../docs/agents/project-profile.md).

**Related skills:** `coordinator`, `real-work`, `tdd` (vertical Red → Green verification), `code-review` (two-axis pre-merge review), `triage`.

## Open Questions

| # | Question | Owner | Resolve by | Blocking? |
|---|----------|-------|------------|-----------|
| _(none)_ | — | — | — | No |

### Resolved

| # | Question | Resolution |
|---|----------|------------|
| Q1 | Quiz option length-parity rule across shipped authoring styles (`ai-software-factory`/`mcp-architecture` word-balanced vs. `cloud-security-architecture` char-balanced) | Resolved Dec 30, 2026 05:27:42 AM PST — User approved dual parity: pass when `word_spread <= 4` (`±2` words) **OR** `char_spread <= 8` (`±4` chars), keeping all 16 shipped **Lessons** untouched while catching visually skewed options. |
| Q2 | `High`-risk CI workflow gate (`.github/workflows/deploy-pages.yml`), TDD seams, `plans/` index hygiene, and merge execution | Resolved Dec 30, 2026 05:27:42 AM PST — User approved editing `.github/workflows/deploy-pages.yml`, testing at public seams (`validate_repo` and CLI `main`), enforcing `plans/README.md` + `plans/archive/README.md` index & relative-link hygiene alongside duplicate-plan checks, and executing end-to-end through squash-merge after CI passes and comments are addressed. |

## Decisions (confirmed)

| Topic | Decision |
|-------|----------|
| Quiz length parity | Default `--max-word-spread 4` (`±2` words) and `--max-char-spread 8` (`±4` chars); a question passes when `word_spread <= max_word_spread or char_spread <= max_char_spread`. |
| Quiz structure & answer variety | Require `>= 1` `[data-question]` per `[data-quiz]`, `>= 2` `.quiz-option` elements and exactly `1` `data-correct="true"` per question, non-empty option text; across `>= 2` questions require `>= 2` unique correct indices, and when `>= 4` questions all have `>= 3` options require `>= 3` unique correct indices and no 3 consecutive identical indices. |
| `<select>` default rule | Follow HTML5 effective initial value semantics: last non-disabled `selected` `<option>`, else first non-disabled `<option>`; missing `value` attribute falls back to normalized visible text. Fail if no non-disabled `<option>` exists or effective value `!= ""`. |
| Link, anchor & confinement rule | Check every `dist/**/*.html` for non-empty `href`/`src`, no bare `href="#"`, no `javascript:` URLs, valid same-document and cross-document `#fragment` IDs (`id` or `<a name>`), and an inlined lexical path-confinement check (`os.path.normpath` + `is_relative_to`) before `.resolve()` or filesystem stat. |
| `plans/` hygiene | When `plans/` exists, fail on duplicate filenames in both `plans/` and `plans/archive/`, missing `plans/README.md` or `plans/archive/README.md`, unindexed active/archived plan files, and broken relative Markdown links outside fenced code blocks and inline code spans. |
| Architecture (`Design-It-Twice`) | Selected a single deep public seam (`validate_repo(root, *, dist=None, max_word_spread=4, max_char_spread=8) -> ValidationReport` plus thin CLI `main(argv) -> int`) over a shallow multi-function orchestrator exposing HTML-parser internals. Callers and tests cross the same interface. |
| Standalone temp-dir build | When `--dist` is omitted, dynamically load `build-teach-site.py` relative to `Path(__file__).resolve().parent` (not `root / "bin"`) into a `tempfile.TemporaryDirectory()` so temporary test fixtures without `bin/` build cleanly and `root` is never mutated. |
| Out of scope | Do not alter shipped `courses/` HTML files or `docs/agents/project-profile.md` (`(once #22 lands)` note left as a non-blocking follow-up after `#22` merges). |

## Grill

**Recorded:** Dec 30, 2026 05:33:30 AM PST

### Design tree

- Validator public interface
  - Single deep `validate_repo()` returning frozen `ValidationReport` + thin CLI `main()` (chosen)
  - Separate per-check public CLI subcommands (rejected: speculative generality, shallow interface)
- Site build source when `--dist` omitted
  - Sibling `Path(__file__).resolve().parent / "build-teach-site.py"` built into `TemporaryDirectory` (chosen)
  - `root / "bin" / "build-teach-site.py"` (rejected: breaks isolated temp fixtures lacking `bin/`)
- HTML parsing & path handling
  - Skip pushing HTML5 void elements onto stack so `<link>`/`<meta>`/`<img>`/`<br>` never corrupt nesting
  - Inlined lexical `os.path.normpath` + `is_relative_to` barrier before `.resolve()` / `.is_file()` / `.exists()`
  - HTML5 `<option>` fallback text value when `value` attribute is omitted
- Quiz parity thresholds
  - Confirmed with user: `word_spread <= 4` OR `char_spread <= 8`
- `plans/` archival & index hygiene
  - Confirmed with user: duplicate filenames + index presence/membership + relative link resolution outside code fences/spans

### Auto-taken (Critical / Low-risk)

| # | Class | Rec | Where applied |
|---|-------|-----|---------------|
| G1 | Critical | Enforce lexical path-confinement barrier (`os.path.normpath` + `is_relative_to`) before calling `.resolve()` or `.is_file()` / `.exists()` on local HTML links and plan Markdown links. | Decisions / Phase 1 |
| G2 | Critical | Fail closed on negative spread thresholds, missing `courses/` directory, empty `courses/`, missing explicit `--dist`, or zero `.html` files in explicit `--dist`. | Decisions / Phase 1 |
| G3 | Low-risk | Guard `HTMLParser` stack against HTML5 void elements and handle HTML5 missing-`value` `<option>` defaults. | Decisions / Phase 1 |
| G4 | Low-risk | Load `build-teach-site.py` from `Path(__file__).resolve().parent` so isolated temp-dir tests run without copying `bin/`. | Decisions / Phase 1 |
| G5 | Low-risk | Note `origin/main` advanced to `8b9a06c` (`docs/agents/project-profile.md` merged for `#30`); confirmed `bin/`, `tests/`, and `.github/` remain under **Engineering** and kept `project-profile.md` unchanged. | Branch / Decisions |

### Remaining (Other → Open Questions)

_(none — Q1 and Q2 were resolved with the user in pre-flight before plan creation)_

## Wave 1: Validator Implementation, Tests & CI Gate <!-- serial -->

**Triggered by:** Coordinator (`Planner` → `Engineering`) — Dec 30, 2026 05:33:30 AM PST

### Phase 1: Implement `bin/validate-courses.py`, Unit Tests & CI Wiring

Status: Complete <!-- Not Started | In Progress | Complete | Abandoned -->
**Triggered by:** Coordinator (`Engineering`) — Dec 30, 2026 05:38:42 AM PST

- [x] Slice 1 (`tdd`): Valid baseline, temp-dir `build_site()` fallback, explicit `--dist` validation, and fail-closed preconditions (`max_word_spread < 0`, `max_char_spread < 0`, missing/empty `courses/`, missing/empty explicit `--dist`).
- [x] Slice 2 (`tdd`): Local `href`/`src` link validation, empty/`#`/`javascript:`/root-relative rejection, same-document and cross-document `#fragment` anchor verification, and lexical path-confinement barrier before `.resolve()`.
- [x] Slice 3 (`tdd`): Quiz structural integrity (`>= 1` question, `>= 2` options, exactly `1` `data-correct="true"`, non-empty text) and dual length parity (`word_spread <= max_word_spread or char_spread <= max_char_spread`).
- [x] Slice 4 (`tdd`): Varied correct-answer index distribution across quiz questions.
- [x] Slice 5 (`tdd`): HTML5 `<select>` effective initial value `""` enforcement (including missing `value` attribute and all-disabled options).
- [x] Slice 6 (`tdd`): `plans/` vs. `plans/archive/` duplicate check, `README.md` index completeness, relative Markdown link validation outside code fences/spans, internal dataclass refactor (`_Quiz`, `_QuizQuestion`, `_QuizOption`, `_SelectControl`, `_SelectOption`), and live-repository integration test.
- [x] Wire `python bin/validate-courses.py --root . --dist dist` into [`.github/workflows/deploy-pages.yml`](../../.github/workflows/deploy-pages.yml) and rename test step to `Run unit tests`.
- [x] Complete Stage 4 checks, probe scan, role-scope guard, self-review, Issue `#22` checkbox sync (ACs #2 and #3; AC #4 awaits PR CI green), and plan write-back.

#### Verification Plan

- `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 14 tests in 1.275s`, `OK`; `3` build-site tests + `11` validator tests).
- `python3 bin/build-teach-site.py --root . --out dist && python3 bin/validate-courses.py --root . --dist dist && rm -rf dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`; `[PASS] 39 HTML file(s), 735 local link(s), 16 quiz(zes) / 63 question(s), 180 select(s), 1 active / 3 archived plan(s) validated.`).
- `python3 bin/validate-courses.py` → `exit code 0` (`[PASS] 39 HTML file(s), 735 local link(s), 16 quiz(zes) / 63 question(s), 180 select(s), 1 active / 3 archived plan(s) validated.`; `dist/` confirmed absent).
- Adjustable threshold bounds tested at both ends in `test_quiz_threshold_bounds_at_zero_and_custom_limits` and `test_valid_course_passes_in_temp_and_explicit_dist_modes`: `max_word_spread=0` / `max_char_spread=0` fail on `(1, 3)` spread, `(1, 0)` and `(0, 3)` pass, and negative values raise `ValueError` (or exit `1` via CLI `main`).
- `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --root /home/antigravity/GCherry/teach --check-probes` → `exit code 0` (`[PASS] Zero [DEBUG-...] probes detected.`).
- `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --root /home/antigravity/GCherry/teach --role engineering` → `exit code 0` (`[PASS] Role 'engineering' write-scope check passed.`).
- Skipped / CI-deferred: Live GitHub Actions execution of `.github/workflows/deploy-pages.yml` (`pull_request` build + `push` deploy) runs in **Release** after pushing `feature/validate-courses`.

#### Phase Summary

Completed Dec 30, 2026 05:38:42 AM PST. Implemented zero-dependency stdlib validator [`bin/validate-courses.py`](../../bin/validate-courses.py) (`chmod +x`) using typed internal dataclasses (`_Quiz`, `_QuizQuestion`, `_QuizOption`, `_SelectControl`, `_SelectOption`) behind the single deep `validate_repo()` + `main()` seam, added 11 TDD regression tests in [`tests/test_validate_courses.py`](../../tests/test_validate_courses.py) covering every failing/passing invariant plus the live repository, and wired `python bin/validate-courses.py --root . --dist dist` into [`.github/workflows/deploy-pages.yml`](../../.github/workflows/deploy-pages.yml) (`Run unit tests` + validator step). Removed `from __future__ import annotations` from `bin/validate-courses.py` so `@dataclass` loads cleanly under `importlib.util.module_from_spec` without requiring callers to register `sys.modules`. All Stage 4 checks passed with `exit code 0`. Handing off to **Reviewer** (`L2` two-axis read-only review) and **Planner** (`T4` Acceptance Check), leaving archival to **Release** (`Mode 1 — pre-merge`).

## Final Recap

- **Scope delivered (`GCherry/teach#22`):**
  - Added [`bin/validate-courses.py`](../../bin/validate-courses.py) (Python 3.12 stdlib only, zero external dependencies) enforcing: (1) local `href`/`src` validity, empty/`#`/`javascript:`/root-relative rejection, same-document and cross-document `#fragment` anchor verification, and lexical path-confinement before `.resolve()`; (2) quiz structural integrity, dual length parity (`word_spread <= 4` **OR** `char_spread <= 8`, preserving all 16 shipped **Lessons** untouched), and varied correct-answer positions; (3) HTML5 `<select>` effective initial value `""` (including missing `value` attributes and all-disabled option lists); and (4) `plans/` vs. `plans/archive/` duplicate detection, `README.md` index completeness, and relative Markdown link checks outside code fences and inline code spans.
  - Added [`tests/test_validate_courses.py`](../../tests/test_validate_courses.py) (`11` tests across all 6 vertical TDD slices plus live-repository verification; `14/14` total with `test_build_teach_site.py`).
  - Wired `python bin/validate-courses.py --root . --dist dist` into [`.github/workflows/deploy-pages.yml`](../../.github/workflows/deploy-pages.yml) on both `pull_request` and `push` to `main`.
- **Follow-up left separate:** Update the parenthetical `(once #22 lands)` note in [`docs/agents/project-profile.md`](../../docs/agents/project-profile.md) after `#22` merges (kept untouched here to stay strictly inside approved plan scope).

## Deployment Plan

- **Reversibility:** Two-way door — `git revert <merge-commit>` on `main` cleanly removes the validator, tests, and CI workflow step without affecting published HTML output, raw `courses/` files, secrets, or databases.
- **Pre-merge checks:** Push `feature/validate-courses` after **Reviewer** (`L2`), **Planner** `Acceptance Check` (`T4`), and **Release** `Mode 1` archival (`plans/validate-courses.md` → `plans/archive/validate-courses.md`). Require green `Deploy Teach to GitHub Pages` PR check (`Run unit tests`, `Build static Teach site`, `Validate course integrity, quiz parity, and plan hygiene`), address any PR/review comments, and sync AC #4 on `#22`.
- **Post-merge verification:** Squash-merge with `--delete-branch --match-head-commit "$EXPECTED_SHA"`, watch post-merge `Deploy Teach to GitHub Pages` (`build` + `deploy`) run on `main` to `conclusion: success`, strip `work-started` from `#22`, post closing verification comment, and prune local branch state.
