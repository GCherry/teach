# Add Validated `project-profile.md` with Course Author & Security Auditor

**Origin:** Dec 30, 2026 — Issue [#30](https://github.com/GCherry/teach/issues/30) (unblocked by [chill-hq#88](https://github.com/GCherry/chill-hq/issues/88))

Add the canonical 6-section `docs/agents/project-profile.md` routing `/teach` **Course** authoring under `courses/` to `Specialty: Course Author`, declaring `Specialty: Security Auditor` as an optional read-only **Reviewer** axis for security-guidance **Lessons** and **Reference Sheets**, keeping `bin/`, `tests/`, and `.github/` under **Engineering**, and linking the profile from `AGENTS.md`.

## For Future Agents

The plan file is the source of truth — a chat summary is not a handoff. Last
step of every agent, including subagents: mark checkboxes `- [x]`; set phase
status; write **Phase Summary**; record **Verification Plan** results. When all
phases are done, fill **Final Recap** and **Deployment Plan**, then archive this
file per the `real-work` skill (Section 3).

**Repo:** `GCherry/teach` (`/home/antigravity/GCherry/teach`) — read [AGENTS.md](../AGENTS.md) before building or testing.

**Branch:** `feature/project-profile-course-author` off `origin/main` (`60695fb471eb27b5eb1049931f15d0c75ed1e623`).

**Domain docs:** [GLOSSARY.md](../GLOSSARY.md), [docs/agents/issue-tracker.md](../docs/agents/issue-tracker.md), [docs/agents/triage-labels.md](../docs/agents/triage-labels.md), [docs/agents/domain.md](../docs/agents/domain.md), plus `chill-hq/docs/agents/project-profile.template.md` and `chill-hq/docs/agents/model-tiers.md`.

**Related skills:** `coordinator`, `real-work`, `writing-for-agents`, `code-review`.

## Open Questions

| # | Question | Owner | Resolve by | Blocking? |
|---|----------|-------|------------|-----------|
| _(none — scope fully determined by Issue #30, `chill-hq#88`, and user authorization)_ | — | — | — | — |

### Resolved

| # | Question | Resolution |
|---|---|---|
| Q1 | Is `chill-hq#88` template/validator ready? | Resolved Dec 30, 2026 05:05:28 AM PST — Yes; `GCherry/chill-hq#88` is `CLOSED` (`0c790bb`) with `docs/agents/project-profile.template.md`, 6-section fail-closed parser in `chill-hq/bin/_policy.py`, and `bin/guard.py --check-profile`. |
| Q2 | How should `Course Author` `Done bar` reference `bin/validate-courses.py` (`#22` still open)? | Resolved Dec 30, 2026 05:05:28 AM PST — Name `python bin/validate-courses.py` (once `#22` lands) and truthfully specify the current local `href`/`src` link, quiz-parity, and empty `<select>` default checks until then so runtime docs stay accurate. |
| Q3 | Are `bin/**`, `tests/**`, and `.github/**` routed via a broad `Engineering` table row? | Resolved Dec 30, 2026 05:05:28 AM PST — No; keep them stated in Row 1's `Basis / Notes` and `## Role Write-Scope Overrides` placeholder so Branches 2 (`how/why`), 4 (`triage`), 6 (`Planner`), 8 (`Reviewer`), and 9 (`Release`) are not intercepted ahead of the default Decision Tree. |

## Decisions (confirmed)

| Topic | Decision |
|---|---|
| **Risk Tier** & Gate | **High** — modifies root `AGENTS.md` and adds `docs/agents/project-profile.md` governing Coordinator routing across all harnesses in `GCherry/teach`. User explicitly authorized completing and merging `#30` after CI passes and PR comments are addressed. |
| Canonical 6-Section Schema | Strictly use the 6 canonical sections validated by `chill-hq/bin/_policy.py`: `Routing Rules`, `Ask First`, `Specialty Roles`, `Model-Tier Overrides`, `Role Write-Scope Overrides`, `Auto-Merge Whitelist`. |
| Wildcard-Free `Write scope` | Use `- Write scope: \`courses/\`` (trailing `/`, never `courses/**`) under `### Course Author`, because `_validate_override_path` rejects `*`, `?`, `<`, `>`. |
| `Specialty: Security Auditor` Handoff | Declare `Security Auditor` as `read-only` at `frontier` tier with `Hands back to: Reviewer` so it serves as an optional **Reviewer** security-accuracy axis for security-guidance **Lessons** and **Reference Sheets**. |
| Domain Vocabulary Compliance | Honor [GLOSSARY.md](../GLOSSARY.md) canonical terms (**Course**, **Mission**, **Lesson**, **Reference Sheet**, **Learning Record**, **Session Handback**, **Zone of Proximal Development**) and omit `_Avoid_` synonyms. |
| Scope Boundary | Do not implement `bin/validate-courses.py` (`#22`) or edit `chill-hq` Coordinator skills (`chill-hq#86`) in this PR. |

## Grill

**Recorded:** Dec 30, 2026 05:05:28 AM PST

### Design tree

- Profile schema & parser compliance (`chill-hq/bin/_policy.py`)
  - 6 canonical sections only; zero stray prose in `## Routing Rules`
  - Empty sections use single-line `_(none — ...)_` placeholders
  - `### Course Author` `Write scope`: `` `courses/` `` (no glob wildcards)
  - `### Security Auditor` `Write scope`: `read-only`, `Hands back to: Reviewer`
- Truthful pre-`#22` verification wording
  - Mention `python bin/validate-courses.py` (once `#22` lands) alongside current manual checks
- Routing specificity
  - Avoid broad `Engineering` table row that would override default Decision Tree branches
- Vocabulary & link hygiene
  - Zero `GLOSSARY.md` `_Avoid_` words in new prose
  - Link `docs/agents/project-profile.md` from `AGENTS.md` under `## Agent skills` and the directory table

### Auto-taken (Critical / Low-risk)

| # | Class | Rec | Where applied |
|---|---|---|---|
| G1 | Critical | Use trailing-slash `courses/` instead of `courses/**` in `Write scope` to satisfy fail-closed `_validate_override_path`. | Decisions / Wave 1 |
| G2 | Critical | Keep `Course Author` `Done bar` truthful about `#22` (`bin/validate-courses.py` is still open) so docs match actual repo code. | Q2 / Wave 1 |
| G3 | Critical | Set `Security Auditor` `Hands back to: Reviewer` and `Write scope: read-only` to match Issue `#30` and pass `guard.py` read-only enforcement. | Decisions / Wave 1 |
| G4 | Low-risk | Avoid broad `Engineering` routing row in `## Routing Rules` so default Decision Tree branches remain intact. | Q3 / Wave 1 |
| G5 | Low-risk | Verify zero `teach/GLOSSARY.md` `_Avoid_` terms in new files/lines and zero broken relative Markdown links. | Wave 1 Verification Plan |

### Remaining (Other -> Open Questions)

_(none — no unresolved product trade-offs or scope expansions)_

## Wave 0: Scope, Grill & Issue Claim <!-- serial -->

**Triggered by:** Coordinator (Planner) — Dec 30, 2026 05:05:28 AM PST

### Phase 0: Plan Creation, Skill Sync, Branch & Issue Claim

Status: Complete
**Triggered by:** Coordinator (Planner) — Dec 30, 2026 05:05:28 AM PST

- [x] Verify `chill-hq#88` (`CLOSED`, `0c790bb`) and `teach#22` (`OPEN`) status plus remote heads in `GCherry/teach`.
- [x] Link `chill-hq/.agents/skills/` into `GCherry/teach` locally (git-ignored) and verify with `sync-skills.py --check`.
- [x] Create isolated branch `feature/project-profile-course-author` off `origin/main` (`60695fb`).
- [x] Author `plans/project-profile-course-author.md` with same-turn `## Grill` and update `plans/README.md`.
- [x] Verify `guard.py --role planner` exits `0`, claim Issue `#30` (`@GCherry`, `work-started`, `ready-for-agent`, drop `needs-triage`), and publish kickoff comment (`#issuecomment-8221823405`).

#### Verification Plan

- `python3 /home/antigravity/GCherry/chill-hq/bin/sync-skills.py --target /home/antigravity/GCherry/teach --check` → exit `0` (`[OK]` for `.agents/skills`, `.claude/skills`, `.cursor/skills`).
- `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --role planner --root /home/antigravity/GCherry/teach` → exit `0` (`[PASS] Role 'planner' write-scope check passed.`).

#### Phase Summary

Completed Dec 30, 2026 05:05:53 AM PST. Confirmed `chill-hq#88` closed (`0c790bb`), `teach#22` still open, no concurrent PRs or branches on `GCherry/teach`, linked shared skills locally into git-ignored directories, branched `feature/project-profile-course-author` off `origin/main` (`60695fb`), verified `guard.py --role planner` exit `0`, and claimed Issue `#30` (`@GCherry`, `work-started`, `ready-for-agent`, removed `needs-triage`, kickoff comment `#issuecomment-8221823405`).

## Wave 1: Author Profile, Link AGENTS.md & Verify Routing <!-- serial -->

**Triggered by:** Coordinator (Docs) — Dec 30, 2026 05:05:57 AM PST

### Phase 1: Create `docs/agents/project-profile.md` and Link from `AGENTS.md`

Status: Complete
**Triggered by:** Coordinator (Docs) — Dec 30, 2026 05:05:57 AM PST

- [x] Author `docs/agents/project-profile.md` using the 6 canonical sections from `chill-hq/docs/agents/project-profile.template.md`.
- [x] Declare `Specialty: Course Author` as default Role for `courses/**` (`Write scope: courses/`, `Model tier: balanced`, loads `teach` + `frontend-design`, `Done bar` covers site build, unit tests, `bin/validate-courses.py` once `#22` lands with current manual fallback, `guard.py --role course-author`, `Dark` + `Light` rendering, and **Session Handback** links).
- [x] Declare `Specialty: Security Auditor` as an optional read-only **Reviewer** axis (`Write scope: read-only`, `Model tier: frontier`, `Hands back to: Reviewer`).
- [x] Update `AGENTS.md` directory table and add `### Project profile` pointer under `## Agent skills`.
- [x] Verify a dry-run Coordinator `Decision Block` for Lesson Issue `#10` routes to `Specialty: Course Author` (not `Engineering`) and passes Invariant 14 rules.

#### Verification Plan

- `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --check-profile --root /home/antigravity/GCherry/teach --require-profile` → exit `0` (`[PASS] Project profile valid (6 section(s), 2 specialty role(s)).`).
- `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --role docs --root /home/antigravity/GCherry/teach` → exit `0` (`[PASS] Role 'docs' write-scope check passed.`).
- `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --check-probes --root /home/antigravity/GCherry/teach` → exit `0` (`[PASS] Zero [DEBUG-...] probes detected.`).
- Specialty write-scope checks:
  - `guard.py --role course-author --files courses/cloud-security-architecture/MISSION.md` → exit `0` (`[PASS] Role 'course-author' write-scope check passed.`).
  - `guard.py --role course-author --files bin/build-teach-site.py` → exit `1` (`course-author: out-of-scope file 'bin/build-teach-site.py'`).
  - `guard.py --role security-auditor --files courses/cloud-security-architecture/MISSION.md` → exit `1` (`security-auditor is strictly read-only; unexpected modified file: courses/cloud-security-architecture/MISSION.md`).
  - `guard.py --role security-auditor --files` → exit `0` (`[PASS] Role 'security-auditor' write-scope check passed.`).
- `python3 bin/build-teach-site.py --out dist && python3 -m unittest discover -s tests -v && rm -rf dist` → exit `0` (`Built Teach portal with 3 course(s) into dist`, `Ran 3 tests in 0.034s`, `OK`).
- Glossary `_Avoid_` scan (via `chill-hq/bin/_repo.py` `parse_glossary_avoid_terms`), relative Markdown link check, and Invariant-14 dry-run `Decision Block` check for Issue `#10` → exit `0` (`[PASS] Zero teach/GLOSSARY.md _Avoid_ terms in new/edited prose.`, `[PASS] 27 relative Markdown links verified across 13 files.`, `[PASS] Dry-run Decision Block for #10 passes Invariant 14 checks.`).
- `python3 /home/antigravity/GCherry/chill-hq/bin/validate.py` → exit `0` (`18/18` invariants passed; `PyYAML`, `shellcheck`, and `pwsh` skipped locally per validator output).

#### Dry-Run Coordinator Decision Block (Lesson Issue `#10`)

```text
Request:   author Lesson 0004 (OpenTofu Layered Stacks, State & Drift) under courses/cloud-security-architecture/ (#10)
Mode:      route-only
Role:      Specialty: Course Author
Basis:     rule "Authoring or updating `/teach` Courses, Lessons, Reference Sheets, Learning Records, `MISSION.md`, `RESOURCES.md`, `NOTES.md`, quizzes, or `assets/` under `courses/` (`courses/**`)" (docs/agents/project-profile.md)
Risk:      Medium — scoped Lesson authoring under `courses/` (`balanced` tier); hands back to Reviewer (optional `Specialty: Security Auditor` axis for security guidance)
Ask first: no
Checked:   AGENTS.md, GLOSSARY.md, docs/agents/project-profile.md (validated via chill-hq/bin/guard.py --check-profile --require-profile), git status --short --branch
```

#### Phase Summary

Completed Dec 30, 2026 05:06:31 AM PST. Created `docs/agents/project-profile.md` (6 canonical sections, `Specialty: Course Author`, `Specialty: Security Auditor`, zero wildcards in `Write scope`, truthful `#22` fallback) and linked it from `AGENTS.md` (directory table + `### Project profile`). All guard, specialty-scope positive/negative, site-build, unit-test, and `chill-hq` 18-invariant checks exited `0`.

## Wave 2: Review, Acceptance Check, Plan Archive & Merge <!-- serial -->

**Triggered by:** Coordinator (Reviewer / Planner / Release) — Dec 30, 2026 05:05:28 AM PST

### Phase 2: Independent Verification, PR CI, Comments & Merge

Status: Not Started
**Triggered by:** Coordinator (Release) — Dec 30, 2026 05:05:28 AM PST

- [ ] Read-only **Reviewer** (`L2`) two-axis verdict (`Standards` + `Spec`) returns `0` blocking findings at verified `HEAD` SHA.
- [ ] Read-only **Planner** `Acceptance Check` (`T4`) grades every checkbox and Issue `#30` criterion `met`.
- [ ] Fill `## Final Recap` and `## Deployment Plan`, archive plan to `plans/archive/project-profile-course-author.md`, and update `plans/README.md` + `plans/archive/README.md`.
- [ ] Open PR closing `#30`, sync Issue `#30` checkboxes, watch CI checks to green, address any PR comments/reviews, and squash-merge pinned to `expectedHeadSha`.
- [ ] Confirm after-merge `Deploy Teach to GitHub Pages` run on `main` succeeds, strip `work-started` from `#30`, publish final comment, and clean local/remote branch state.

#### Verification Plan

- `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --check-clean --root /home/antigravity/GCherry/teach` → exit `0` before/after read-only subagent passes.
- `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --role release --root /home/antigravity/GCherry/teach --files plans/archive/project-profile-course-author.md plans/README.md plans/archive/README.md` → exit `0`.
- `gh pr checks <pr> -R GCherry/teach --watch` → all required checks `SUCCESS`; after-merge `gh run watch` on `main` → `success`.

#### Phase Summary

_(write when phase completes)_

## Final Recap

_(write when all phases complete)_

## Deployment Plan

_(write when all phases complete)_
