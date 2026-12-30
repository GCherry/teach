# Project Profile: teach

Repository-specific **Coordinator** configuration for `GCherry/teach` (scaffolded from `chill-hq/docs/agents/project-profile.template.md`). Routes `/teach` **Course** authoring under `courses/` to `Specialty: Course Author`, declares `Specialty: Security Auditor` as an optional read-only **Reviewer** axis for security-guidance **Lessons** and **Reference Sheets**, and keeps `bin/`, `tests/`, and `.github/` under **Engineering**.

Validate changes locally with:

```sh
python3 <chill-hq>/bin/guard.py --check-profile --root <teach-repo> --require-profile
```

## Routing Rules

| Condition | Role | Basis / Notes |
|---|---|---|
| Authoring or updating `/teach` Courses, Lessons, Reference Sheets, Learning Records, `MISSION.md`, `RESOURCES.md`, `NOTES.md`, quizzes, or `assets/` under `courses/` (`courses/**`) | Specialty: Course Author | Default Role for `courses/**`; loads `teach` + `frontend-design` (`bin/**`, `tests/**`, and `.github/**` stay in Engineering) |
| Optional Reviewer security-accuracy pass on Lessons or Reference Sheets tagged or scoped as security guidance (or on-demand security audit under `courses/`) | Specialty: Security Auditor | Optional read-only Reviewer axis catching insecure cloud, IAM, policy, secrets, or defensive examples before publishing |

## Ask First

- Modifying `bin/build-teach-site.py`, `bin/validate-courses.py` (once #22 lands), GitHub Pages deployment workflows (`.github/workflows/`), site-wide layout templates, or root `AGENTS.md` without an approved plan (Risk: High)
- Destructive git history rewrites on `main` or deletion of published Courses under `courses/` (Risk: Critical)

## Specialty Roles

### Course Author
- Trigger: Authoring or updating interactive Lessons, printable Reference Sheets, Learning Records, quizzes, `MISSION.md`, `RESOURCES.md`, `NOTES.md`, or `assets/` under `courses/`
- Write scope: `courses/`
- Model tier: balanced
- Done bar: Load `teach` and `frontend-design`; `python bin/build-teach-site.py --out dist`, `python -m unittest discover -s tests`, `python bin/validate-courses.py` (once #22 lands; until then verify zero broken local `href`/`src` links in `dist/`, balanced quiz option lengths and answer positions, and empty `<select>` defaults), and `python3 <chill-hq>/bin/guard.py --role course-author --root <teach-repo>` exit `0`; verify `1A Atelier` `Dark` + `Light` theme rendering and clipboard + pre-filled GitHub Issue Session Handback links
- Hands back to: Reviewer

### Security Auditor
- Trigger: Optional Reviewer security-accuracy axis for Lessons or Reference Sheets tagged as security guidance (cloud, IAM, OPA, secrets, STRIDE, MITRE ATT&CK/ATLAS), or on-demand Course security sweep
- Write scope: read-only
- Model tier: frontier
- Done bar: Read-only security-accuracy findings report verifying technical policies, IAM/network examples, and defensive guidance with verified `file:line` citations, Risk Tier classification, and `python3 <chill-hq>/bin/guard.py --check-clean --root <teach-repo>` exiting `0`
- Hands back to: Reviewer

## Model-Tier Overrides

_(none — uses default semantic model tiers from `chill-hq/docs/agents/model-tiers.md`; `Course Author` runs at `balanced` and `Security Auditor` runs at `frontier`)_

## Role Write-Scope Overrides

_(none — `Course Author` write scope `courses/` and `Security Auditor` `read-only` live under `## Specialty Roles`; `bin/`, `tests/`, and `.github/` stay in Engineering)_

## Auto-Merge Whitelist

_(none — merges to `main` follow standard Coordinator Merge Bar and Release authorization rules)_
