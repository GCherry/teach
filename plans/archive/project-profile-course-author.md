# Add Validated `project-profile.md` with Course Author & Security Auditor

**Origin:** Dec 30, 2026 — Issue [#30](https://github.com/GCherry/teach/issues/30) (unblocked by [chill-hq#88](https://github.com/GCherry/chill-hq/issues/88))

Add the canonical 6-section `docs/agents/project-profile.md` routing `/teach` **Course** authoring under `courses/` to `Specialty: Course Author`, declaring `Specialty: Security Auditor` as an optional read-only **Reviewer** axis for security-guidance **Lessons** and **Reference Sheets**, keeping `bin/`, `tests/`, and `.github/` under **Engineering**, and linking the profile from `AGENTS.md`.

## For Future Agents

The plan file is the source of truth — a chat summary is not a handoff. Last
step of every agent, including subagents: mark checkboxes `- [x]`; set phase
status; write **Phase Summary**; record **Verification Plan** results. When all
phases are done, fill **Final Recap** and **Deployment Plan**, then archive this
file per the `real-work` skill (Section 3).

**Repo:** `GCherry/teach` (`/home/antigravity/GCherry/teach`) — read [AGENTS.md](../../AGENTS.md) before building or testing.

**Branch:** `feature/project-profile-course-author` off `origin/main` (`60695fb471eb27b5eb1049931f15d0c75ed1e623`).

**Domain docs:** [GLOSSARY.md](../../GLOSSARY.md), [docs/agents/issue-tracker.md](../../docs/agents/issue-tracker.md), [docs/agents/triage-labels.md](../../docs/agents/triage-labels.md), [docs/agents/domain.md](../../docs/agents/domain.md), plus `chill-hq/docs/agents/project-profile.template.md` and `chill-hq/docs/agents/model-tiers.md`.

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
| Domain Vocabulary Compliance | Honor [GLOSSARY.md](../../GLOSSARY.md) canonical terms (**Course**, **Mission**, **Lesson**, **Reference Sheet**, **Learning Record**, **Session Handback**, **Zone of Proximal Development**) and omit `_Avoid_` synonyms. |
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
  - `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --role course-author --root /home/antigravity/GCherry/teach --files courses/cloud-security-architecture/MISSION.md` → exit `0` (`[PASS] Role 'course-author' write-scope check passed.`).
  - `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --role course-author --root /home/antigravity/GCherry/teach --files bin/build-teach-site.py` → exit `1` (`course-author: out-of-scope file 'bin/build-teach-site.py'`).
  - `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --role security-auditor --root /home/antigravity/GCherry/teach --files courses/cloud-security-architecture/MISSION.md` → exit `1` (`security-auditor is strictly read-only; unexpected modified file: courses/cloud-security-architecture/MISSION.md`).
  - `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --role security-auditor --root /home/antigravity/GCherry/teach --files` → exit `0` (`[PASS] Role 'security-auditor' write-scope check passed.`).
- `python3 bin/build-teach-site.py --out dist && python3 -m unittest discover -s tests -v && rm -rf dist` → exit `0` (`Built Teach portal with 3 course(s) into dist`, `Ran 3 tests in 0.034s`, `OK`).
- Glossary `_Avoid_` scan (using `chill-hq/bin/_repo.py` `parse_glossary_avoid_terms`; strips fenced blocks, inline code, `Basis / Notes` table header, and `GitHub Pages` proper name across `docs/agents/project-profile.md`, `plans/project-profile-course-author.md`, and new/edited `AGENTS.md` lines containing `project-profile.md`, `### Project profile`, or `Coordinator routing`):
  ```sh
  python3 -c "import re,sys; from pathlib import Path; sys.path.insert(0,'/home/antigravity/GCherry/chill-hq/bin'); from _repo import parse_glossary_avoid_terms; r=Path('/home/antigravity/GCherry/teach'); terms=parse_glossary_avoid_terms(r/'GLOSSARY.md'); pats=[(t,re.compile(rf'(?<![A-Za-z0-9_]){re.escape(t)}(?![A-Za-z0-9_])',re.I)) for t in terms]; fc=re.compile(r'\x60\x60\x60.*?\x60\x60\x60',re.S); ic=re.compile(r'\x60[^\x60]*\x60'); ag='\n'.join(l for l in (r/'AGENTS.md').read_text().splitlines() if any(k in l for k in ('project-profile.md','### Project profile','Coordinator routing'))); targets=[('docs/agents/project-profile.md',(r/'docs/agents/project-profile.md').read_text()),('plans/project-profile-course-author.md',(r/'plans/project-profile-course-author.md').read_text()),('AGENTS.md(added)',ag)]; hits=[(lbl,i,t,l.strip()) for lbl,txt in targets for i,l in enumerate(fc.sub(lambda m:'\n'*m.group(0).count('\n'),txt).splitlines(),1) for m in [ic.sub(' ',l).replace('Basis / Notes',' ').replace('GitHub Pages',' ')] for t,p in pats if p.search(m)]; assert not hits, hits; print(f'[PASS] 0 _Avoid_ hits across {len(targets)} targets ({len(terms)} terms)')"
  ```
  → exit `0` (`[PASS] 0 _Avoid_ hits across 3 targets (22 terms)`).
- Relative Markdown link check (all `*.md` at repo root plus `docs/` and `plans/`, stripping fenced blocks and ignoring `http://`, `https://`, `mailto:`, `file://`):
  ```sh
  python3 -c "import re; from pathlib import Path; r=Path('/home/antigravity/GCherry/teach'); mds=sorted([*r.glob('*.md'),*(r/'docs').rglob('*.md'),*(r/'plans').rglob('*.md')]); fc=re.compile(r'\x60\x60\x60.*?\x60\x60\x60',re.S); lr=re.compile(r'(?<!\!)\[[^\]]*\]\(([^)#\s]+)(?:#[^)\s]*)?\)'); links=[(m.relative_to(r),t) for m in mds for t in lr.findall(fc.sub('',m.read_text())) if not t.startswith(('http://','https://','mailto:','file://'))]; broken=[(str(m),t) for m,t in links if not (r/m).parent.joinpath(t).resolve().exists()]; assert not broken, broken; print(f'[PASS] {len(links)} relative links across {len(mds)} files')"
  ```
  → exit `0` (`[PASS] 27 relative links across 13 files`: `AGENTS.md`, `CLAUDE.md`, `GLOSSARY.md`, `README.md`, `docs/agents/{domain,issue-tracker,project-profile,triage-labels}.md`, `plans/{README,project-profile-course-author}.md`, `plans/archive/{README,cloud-security-architecture,mcp-architecture-course}.md`).
- Dry-run `Decision Block` Invariant-14 contract check (local mirror of `chill-hq/bin/validate.py` `validate_coordinator_contracts` rules against the `text` block below, since Invariant 14 only scans `chill-hq/.agents/skills/coordinator/sample-requests.md`):
  ```sh
  python3 -c "import re; from pathlib import Path; txt=Path('/home/antigravity/GCherry/teach/plans/project-profile-course-author.md').read_text(); b=re.search(r'\x60\x60\x60text\n(.*?)\n\x60\x60\x60',txt,re.S).group(1); p={k.strip():v.strip() for k,v in (l.split(':',1) for l in b.splitlines())}; req=('Request','Mode','Role','Basis','Risk','Ask first','Checked'); assert all(p.get(k) for k in req), p; assert p['Mode'] in {'route-only','live'}; assert re.match(r'^Specialty:\s+[A-Za-z][A-Za-z0-9 _-]*$',p['Role']); assert p['Basis'].startswith('rule \"'); assert re.split(r'[\s—-]+',p['Risk'],maxsplit=1)[0] in {'Low','Medium','High','Critical'}; print('[PASS] Dry-run Decision Block passes Invariant-14 contract rules')"
  ```
  → exit `0` (`[PASS] Dry-run Decision Block passes Invariant-14 contract rules`).
- `python3 /home/antigravity/GCherry/chill-hq/bin/validate.py` → exit `0` (`18/18` invariants passed; `PyYAML`, `shellcheck`, and `pwsh` skipped locally per validator output).

#### Dry-Run Coordinator Decision Block (Lesson Issue `#10`)

```text
Request:   author Lesson 0004 (OpenTofu Layered Stacks, State & Drift) under courses/cloud-security-architecture/ (#10)
Mode:      route-only
Role:      Specialty: Course Author
Basis:     rule "Authoring or updating `/teach` Courses, Lessons, Reference Sheets, Learning Records, `MISSION.md`, `RESOURCES.md`, `NOTES.md`, quizzes, or `assets/` under `courses/` (`courses/**`)" (docs/agents/project-profile.md)
Risk:      Medium — scoped Lesson authoring under `courses/` (`balanced` tier); hands back to Reviewer (optional `Specialty: Security Auditor` axis for security guidance)
Ask first: no
Checked:   AGENTS.md, GLOSSARY.md, plans/README.md, docs/agents/project-profile.md (validated via chill-hq/bin/guard.py --check-profile --require-profile), git status --short --branch
```

#### Phase Summary

Completed Dec 30, 2026 05:06:31 AM PST (verification commands tightened in Round 1 fix). Created `docs/agents/project-profile.md` (6 canonical sections, `Specialty: Course Author`, `Specialty: Security Auditor`, zero wildcards in `Write scope`, truthful `#22` fallback) and linked it from `AGENTS.md` (directory table + `### Project profile`). All guard, specialty-scope positive/negative, site-build, unit-test, glossary, link, Decision Block, and `chill-hq` 18-invariant checks passed as expected (exit `0` for positive checks and exit `1` for negative scope assertions).

## Wave 2: Review, Acceptance Check, Plan Archive & Merge <!-- serial -->

**Triggered by:** Coordinator (Reviewer / Planner / Release) — Dec 30, 2026 05:05:28 AM PST

### Phase 2: Independent Verification, PR CI, Comments & Merge

Status: Complete
**Triggered by:** Coordinator (Release) — Dec 30, 2026 05:13:03 AM PST

- [x] Read-only **Reviewer** (`L2`) two-axis verdict (`Standards` + `Spec`) returns `0` blocking findings at verified `HEAD` SHA (`be2c736`).
- [x] Read-only **Planner** `Acceptance Check` (`T4`) grades every checkbox and Issue `#30` criterion `met`.
- [x] Fill `## Final Recap` and `## Deployment Plan`, archive plan to `plans/archive/project-profile-course-author.md`, and update `plans/README.md` + `plans/archive/README.md`.
- [ ] Open PR closing `#30`, sync Issue `#30` checkboxes, watch CI checks to green, address any PR comments/reviews, and squash-merge pinned to `expectedHeadSha`. (Executes immediately in **Release** Modes 1–2.)
- [ ] Confirm after-merge `Deploy Teach to GitHub Pages` run on `main` succeeds, strip `work-started` from `#30`, publish final comment, and clean local/remote branch state. (Executes immediately in **Release** Mode 3.)

#### Verification Plan

- `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --check-clean --root /home/antigravity/GCherry/teach` → exit `0` before/after read-only subagent passes (`[PASS] Working tree is clean.`).
- `python3 /home/antigravity/GCherry/chill-hq/bin/guard.py --role release --root /home/antigravity/GCherry/teach --files plans/archive/project-profile-course-author.md plans/README.md plans/archive/README.md` → exit `0`.
- `gh pr checks <pr> -R GCherry/teach --watch` → all required checks `SUCCESS`; after-merge `gh run watch` on `main` → `success`.

#### Phase Summary

Completed pre-merge Dec 30, 2026 05:13:03 AM PST. **Reviewer** (`L2`) Round 1 caught `B1` (`Weak Verification Evidence`) plus Notes 1–4, resolved in `be2c736`. **Reviewer** Round 2 (`Narrowing Gate`) returned `Exit L2-Clean` (`Standards: CLEAN`, `Spec: CLEAN`, `0` blocking). **Planner** `Acceptance Check` (`T4`, Run 1) returned `ACCEPT` (`0` gaps across all Phase 0–1 items and Issue `#30` ACs). Archived plan from `plans/project-profile-course-author.md` to `plans/archive/project-profile-course-author.md` with updated relative links and both index tables for **Release** `Mode 1 — pre-merge` → `Mode 2 — merge` → `Mode 3 — after-merge`.

## Final Recap

Resolved Issue [#30](https://github.com/GCherry/teach/issues/30) on `feature/project-profile-course-author` off `origin/main` (`60695fb`):

- **`docs/agents/project-profile.md`:** Added the canonical 6-section Coordinator profile (`Routing Rules`, `Ask First`, `Specialty Roles`, `Model-Tier Overrides`, `Role Write-Scope Overrides`, `Auto-Merge Whitelist`) validated by `chill-hq/bin/guard.py --check-profile --require-profile`. Routes `courses/**` to `Specialty: Course Author` (`Write scope: courses/`, `Model tier: balanced`, loads `teach` + `frontend-design`, truthful `bin/validate-courses.py` `#22` fallback alongside site build/tests/`Dark`+`Light`/**Session Handback** checks) and declares `Specialty: Security Auditor` (`Write scope: read-only`, `Model tier: frontier`, `Hands back to: Reviewer`) as an optional security-accuracy axis. `bin/`, `tests/`, and `.github/` stay in **Engineering**.
- **`AGENTS.md`:** Listed `project-profile.md` in the `docs/agents/` table row and added the `### Project profile` pointer under `## Agent skills`.
- **Verification & Review:** Verified `guard.py --check-profile --require-profile` (`6 section(s), 2 specialty role(s)`), specialty write-scope positive/negative assertions, `build-teach-site.py` (3 courses), `unittest` (3/3 `OK`), glossary `_Avoid_` scan (`0` hits across 22 terms), relative link check (`27` links across `13` files), dry-run `Decision Block` for Lesson Issue `#10` (`Role: Specialty: Course Author`), and `chill-hq/bin/validate.py` (`18/18` invariants). Passed **Reviewer** Round 2 (`Exit L2-Clean`) and **Planner** `Acceptance Check` Run 1 (`ACCEPT`).
- **Deferred follow-ups:** `GCherry/teach#22` (`bin/validate-courses.py`), `GCherry/chill-hq#86` (Coordinator `teach` routing), and optional `README.md` parity update (`teach/README.md:9`).

## Deployment Plan

**Reversibility:** Two-way door (pure docs/agent-routing configuration; revertible via single PR revert with zero runtime build/site schema changes).

1. Push `feature/project-profile-course-author` and confirm `git ls-remote` matches `HEAD`.
2. Sync all 5 Issue `#30` acceptance-criteria checkboxes to `- [x]`, open PR targeting `main` with `Closes #30` and `## Code Review Summary`.
3. Watch `.github/workflows/deploy-pages.yml` PR build checks until `SUCCESS`, inspect and address any PR review comments/threads.
4. Squash-merge pinned to `expectedHeadSha` (`--delete-branch --match-head-commit`, never `--admin`/`--bypass`).
5. Confirm after-merge `Deploy Teach to GitHub Pages` run on `main` succeeds, remove `work-started` from `#30` (`GCherry/teach` has no `issue-hygiene.yml` yet), publish final resolution comment on `#30`, prune/sync local `main`, and emit Coordinator **End Summary**.
