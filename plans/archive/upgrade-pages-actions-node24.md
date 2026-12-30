# Upgrade GitHub Actions in `deploy-pages.yml` to Node 24 Majors

**Origin:** Dec 30, 2026 — GitHub Issue [#45](https://github.com/GCherry/teach/issues/45) (observed in post-merge run [#52831196039](https://github.com/GCherry/teach/actions/runs/52831196039) after PR `#44` / `8c7daa6`)

Upgrade the 5 official GitHub Actions in [`.github/workflows/deploy-pages.yml`](../../.github/workflows/deploy-pages.yml) to their `node24`-native major releases, add a monthly `.github/dependabot.yml` configuration for `github-actions`, add a zero-dependency stdlib workflow regression test in `tests/test_deploy_pages_workflow.py`, and verify zero Node.js 20 deprecation annotations on both PR `build` and post-merge `main` `build` + `deploy` runs.

## For Future Agents

The plan file is the source of truth — a chat summary is not a handoff. Last
step of every agent, including subagents: mark checkboxes `- [x]`; set phase
status; write **Phase Summary**; record **Verification Plan** results. When all
phases are done, fill **Final Recap** and **Deployment Plan**, then archive this
file per the real-work skill (Section 3).

**Repo:** `GCherry/teach` (`/home/antigravity/GCherry/teach`) — read [`AGENTS.md`](../../AGENTS.md) and [`docs/agents/project-profile.md`](../../docs/agents/project-profile.md) before building or testing.

**Branch:** `chore/upgrade-pages-actions-node24` off `origin/main` (`8c7daa6`).

**Domain docs:** [`GLOSSARY.md`](../../GLOSSARY.md), [`docs/agents/issue-tracker.md`](../../docs/agents/issue-tracker.md), [`docs/agents/project-profile.md`](../../docs/agents/project-profile.md).

**Related skills:** `coordinator`, `real-work`, `tdd`, `code-review`, `triage`.

## Open Questions

| # | Question | Owner | Resolve by | Blocking? |
|---|----------|-------|------------|-----------|
| _(none)_ | — | — | — | No |

### Resolved

| # | Question | Resolution |
|---|----------|------------|
| Q1 | Whether to include `.github/dependabot.yml` (`package-ecosystem: "github-actions"`) (AC #2) | Resolved Dec 30, 2026 12:59:21 PM PST — User approved adding monthly `.github/dependabot.yml` (`version: 2`, `package-ecosystem: "github-actions"`, `directory: "/"`, `interval: "monthly"`). |
| Q2 | `High`-risk CI workflow gate, TDD seam, and merge authorization | Resolved Dec 30, 2026 12:59:21 PM PST — User approved editing `.github/workflows/deploy-pages.yml` (`Risk: High` Ask-First Gate in `project-profile.md`), adding stdlib workflow regression test `tests/test_deploy_pages_workflow.py`, and squash-merging once PR CI passes and comments are clear so post-merge `main` deploy zero-annotation verification (AC #3) completes end to end. |

## Decisions (confirmed)

| Topic | Decision |
|-------|----------|
| Upgraded action tags | `actions/checkout@v7`, `actions/setup-python@v7`, `actions/configure-pages@v6`, `actions/upload-pages-artifact@v5`, `actions/deploy-pages@v5` (all verified `node24`-native with compatible inputs/outputs). |
| Dependabot config | Create `.github/dependabot.yml` with `version: 2`, `package-ecosystem: "github-actions"`, `directory: "/"`, `schedule.interval: "monthly"`. |
| Workflow test seam | Stdlib-only `tests/test_deploy_pages_workflow.py` (zero `PyYAML`) asserting minimum `node24` major floors (`>=`: `checkout>=5`, `setup-python>=6`, `configure-pages>=6`, `upload-pages-artifact>=5`, `deploy-pages>=5`) so future Dependabot bumps pass without test churn, plus verifying `.github/dependabot.yml` settings. |
| Baseline warning | Confirmed via `gh api repos/GCherry/teach/check-runs/163541077478/annotations` (warning on `actions/checkout@v4`, `actions/configure-pages@v5`, `actions/setup-python@v5`, `actions/upload-artifact@v4`). |

## Grill

**Recorded:** Dec 30, 2026 01:00:28 PM PST

### Design tree

- Action version assertions in unit test
  - Minimum major floor (`>=`) for each `node24`-capable major (chosen: survives future Dependabot `@v8+` upgrades while catching any downgrade to Node 20 tags)
  - Exact tag equality (`==`) (rejected: breaks every Dependabot PR)
- Workflow YAML parsing in unit test
  - Python 3.12 stdlib `re` / line parsing (chosen: CI `actions/setup-python@v7` installs zero third-party packages)
  - `import yaml` (`PyYAML`) (rejected: fails in bare CI environment)
- SHA-pinned action support
  - Accept `@v<major>` or SHA + `# v<major>` trailing comment when extracting majors (chosen: future-proof if actions are ever SHA-pinned)

### Auto-taken (Critical / Low-risk)

| # | Class | Rec | Where applied |
|---|-------|-----|---------------|
| G1 | Critical | Do not import `PyYAML` in `tests/test_deploy_pages_workflow.py` so bare GitHub Actions runners stay zero-dependency. | Decisions / Phase 1 |
| G2 | Low-risk | Use minimum `node24` major floor (`>=`) rather than exact equality (`==`) so monthly Dependabot PRs pass automatically. | Decisions / Phase 1 |
| G3 | Low-risk | Verify zero Node.js 20 deprecation annotations programmatically via `gh api repos/GCherry/teach/check-runs/<job_id>/annotations` on both PR `build` and post-merge `main` `build` + `deploy` jobs. | Phase 1 / Deployment Plan |

### Remaining (Other → Open Questions)

_(none — Q1 and Q2 resolved with the user in pre-flight)_

## Wave 1: Node 24 Action Upgrades, Dependabot & Regression Test <!-- serial -->

**Triggered by:** Coordinator (`Planner` → `Engineering`) — Dec 30, 2026 01:00:28 PM PST

### Phase 1: Add Workflow Regression Test, Upgrade `deploy-pages.yml` & Add `dependabot.yml`

Status: Complete <!-- Not Started | In Progress | Complete | Abandoned -->
**Triggered by:** Coordinator (`Engineering`) — Dec 30, 2026 01:01:16 PM PST

- [x] Red (`tdd`): Create `tests/test_deploy_pages_workflow.py` (stdlib only) enforcing minimum `node24` action majors (`>=`) across `.github/workflows/*.yml` and monthly `.github/dependabot.yml` config; confirmed Red against `8c7daa6` (`5` Node 20 action failures + missing `.github/dependabot.yml`).
- [x] Green: Upgrade all 5 action tags in [`.github/workflows/deploy-pages.yml`](../../.github/workflows/deploy-pages.yml) to `actions/checkout@v7`, `actions/setup-python@v7`, `actions/configure-pages@v6`, `actions/upload-pages-artifact@v5`, and `actions/deploy-pages@v5`.
- [x] Green: Create [`.github/dependabot.yml`](../../.github/dependabot.yml) (`version: 2`, `package-ecosystem: "github-actions"`, `directory: "/"`, `schedule.interval: "monthly"`).
- [x] Run Stage 4 checks (`unittest`, `build-teach-site.py` + `validate-courses.py`, standalone `validate-courses.py`, `guard.py --check-probes`, `guard.py --role engineering`), tick AC #1 on Issue `#45`, and complete plan write-back.

#### Verification Plan

- `python3 -m unittest tests.test_deploy_pages_workflow -v` → **Red:** exit `1` (`2` failures: 5 Node 20 action tags + missing `.github/dependabot.yml`). **Green:** included in full suite below (`exit code 0`).
- `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 16 tests in 1.450s`, `OK`; `3` build-site + `2` workflow + `11` validator tests).
- `python3 bin/build-teach-site.py --root . --out dist && python3 bin/validate-courses.py --root . --dist dist && rm -rf dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`; `[PASS] 39 HTML file(s), 735 local link(s), 16 quiz(zes) / 63 question(s), 180 select(s), 1 active / 4 archived plan(s) validated.`).
- `python3 bin/validate-courses.py` → `exit code 0` (`dist/` confirmed absent).
- `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --root /home/antigravity/GCherry/teach --check-probes` → `exit code 0` (`[PASS] Zero [DEBUG-...] probes detected.`).
- `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --root /home/antigravity/GCherry/teach --role engineering` → `exit code 0` (`[PASS] Role 'engineering' write-scope check passed.`).
- Deferred to **Release** CI/post-merge: PR `build` and post-merge `main` `build` + `deploy` runs pass with `0` Node.js 20 deprecation annotations via `gh api repos/GCherry/teach/check-runs/<job_id>/annotations`.

#### Phase Summary

Completed Dec 30, 2026 01:01:16 PM PST. Added stdlib-only [`tests/test_deploy_pages_workflow.py`](../../tests/test_deploy_pages_workflow.py) (verified Red first against `8c7daa6`), upgraded all 5 official GitHub Actions in [`.github/workflows/deploy-pages.yml`](../../.github/workflows/deploy-pages.yml) to `node24`-native major releases (`checkout@v7`, `setup-python@v7`, `configure-pages@v6`, `upload-pages-artifact@v5`, `deploy-pages@v5`), and added monthly [`.github/dependabot.yml`](../../.github/dependabot.yml) for `github-actions`. All Stage 4 checks exited `0` (`16/16` unit tests). Handing off to **Reviewer** (`L2`) and **Planner** (`T4`), leaving archival and live zero-annotation verification to **Release**.

## Final Recap

- **Scope delivered (`GCherry/teach#45`):**
  - Upgraded `.github/workflows/deploy-pages.yml` from Node 20 action tags to `node24`-native majors: `actions/checkout@v7`, `actions/setup-python@v7`, `actions/configure-pages@v6`, `actions/upload-pages-artifact@v5` (pulls `actions/upload-artifact@v7`), and `actions/deploy-pages@v5`.
  - Added monthly `.github/dependabot.yml` (`version: 2`, `package-ecosystem: "github-actions"`, `directory: "/"`, `interval: "monthly"`).
  - Added zero-dependency stdlib regression test `tests/test_deploy_pages_workflow.py` enforcing minimum `node24` action majors (`>=`) across `.github/workflows/*.yml` and monthly Dependabot config (`16/16` total tests passing).

## Deployment Plan

- **Reversibility:** Two-way door — `git revert <merge-commit>` on `main` restores the previous action tags and removes `.github/dependabot.yml` and `tests/test_deploy_pages_workflow.py` with zero impact on Course content or published HTML.
- **Pre-merge checks:** Archive plan (`plans/archive/upgrade-pages-actions-node24.md`), push branch, open PR closing `#45`, confirm `build` succeeds with `0` Node.js 20 deprecation annotations via `gh api repos/GCherry/teach/check-runs/<pr_build_job_id>/annotations`, and inspect PR comments.
- **Post-merge verification:** Squash-merge with `--delete-branch --match-head-commit`, watch post-merge `Deploy Teach to GitHub Pages` (`build` + `deploy`) run on `main` to `conclusion: success`, verify `0` Node.js 20 annotations on both `build` and `deploy` jobs, tick AC #3 on `#45`, strip `work-started`, post closing verification comment, and prune local branch state.
