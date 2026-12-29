# Zero-Trust Cloud Security Architecture Course (`courses/cloud-security-architecture/`)

**Origin:** Dec 5, 2026 03:07:19 PM PST — User request via `/coordinator` targeting [`GCherry/teach#3`](https://github.com/GCherry/teach/issues/3) (starting with unblocked Course Setup [`GCherry/teach#4`](https://github.com/GCherry/teach/issues/4)).

Build a focused, multi-session `/teach` **Course** (`courses/cloud-security-architecture/`) grounded in [ChiefGyk3D/Clouds-Against-Humanity](https://github.com/ChiefGyk3D/Clouds-Against-Humanity) with **4 Phases**, **4 printable Reference Sheets** (`0001`–`0004`), and **13 interactive Lessons** (`0001`–`0013`) calibrated sequentially through **Learning Records** and **Session Handback** loops under a strict `$0` local-first lab constraint.

## For Future Agents

The plan file is the source of truth — a chat summary is not a handoff. Last
step of every agent, including subagents: mark checkboxes `- [x]`; set phase
status; write **Phase Summary**; record **Verification Plan** results. When all
phases are done, fill **Final Recap** and **Deployment Plan**, then archive this
file per the `real-work` skill (Section 3).

**Repo:** `GCherry/teach` (`/home/antigravity/GCherry/teach`) — read [`AGENTS.md`](../../AGENTS.md) before building or testing.

**Branch:** Setup ran on `feature/cloud-security-architecture-setup` off `main` (`a4399e2`); each subsequent sub-issue (`#5`–`#21`) used its own isolated feature branch off `main` along the sequential dependency frontier (final capstone and archival on `feature/cloud-security-architecture-lesson-0013`).

**Domain docs:** [`GLOSSARY.md`](../../GLOSSARY.md), [`docs/agents/issue-tracker.md`](../../docs/agents/issue-tracker.md), [`docs/agents/triage-labels.md`](../../docs/agents/triage-labels.md), [`docs/agents/domain.md`](../../docs/agents/domain.md).

**Related skills:** `coordinator`, `real-work`, `teach`, `code-review`, `tdd`.

## Open Questions

_(None — all open questions resolved prior to archival.)_

### Resolved

| # | Question | Resolution |
|---|---|---|
| 1 | Which exact paths in `ChiefGyk3D/Clouds-Against-Humanity` (`main`) exist for `RESOURCES.md` citations? | Resolved Dec 5, 2026 03:08:14 PM PST — Verified default branch `main` and exact file paths via `gh api repos/ChiefGyk3D/Clouds-Against-Humanity/git/trees/HEAD?recursive=1` (`.spacelift/policies/{plan,push}.rego`, `stacks/{00-foundation..50-edge}`, `docs/threat-model/*.threat-dragon.json`, `scripts/ci_cost_gate.sh`, `labs/{demo-monitoring,cross-tenant-dlp,email-security}`, and `docs/wiki/*.md`) — see Wave 0 Phase Summary. |
| 2 | Should **Session Handback** scores from completed **Lessons** modify subsequent **Lesson** pacing or insert remediation drills? | Resolved Dec 29, 2026 — Checked `GCherry/teach` issues before each **Lesson** (`#6`–`#21`): `0` learner **Session Handback** issues were submitted during authoring, so every **Lesson** calibrated cleanly to `NOTES.md` and `learning-records/0001-baseline.md`. Future learner handbacks can append sequential **Learning Records** and remediation drills directly inside `courses/cloud-security-architecture/`. |

## Decisions (confirmed)

| Topic | Decision |
|---|---|
| Course identity | Slug `cloud-security-architecture`, titled **Zero-Trust Cloud Security Architecture**, anchored in [`GCherry/teach#3`](https://github.com/GCherry/teach/issues/3) and `ChiefGyk3D/Clouds-Against-Humanity`. |
| Learner baseline & ZPD | Intermediate software engineer fluent in Git, CLIs, APIs, JSON/YAML, and Docker; skip developer-tooling primers and target OpenTofu, DigitalOcean VPC/firewalls, Twingate ZTNA, Spacelift + OPA/Rego, Doppler, Threat Dragon (`STRIDE`/`ATT&CK`/`ATLAS`), and SIEM/Prometheus cross-boundary telemetry. |
| Cost & environment | Strictly `$0` local-first execution for all required labs; optional live-cloud provisioning appears only as a stretch checklist in **Lesson 0013** (`#21`). |
| Curriculum structure | Setup (`#4`) + 4 sequential Phases: 4 printable **Reference Sheets** (`#5`, `#9`, `#14`, `#18`) gating 13 interactive **Lessons** (`#6`–`#8`, `#10`–`#13`, `#15`–`#17`, `#19`–`#21`) so Reference Drawer links always resolve. |
| Design system & assets | Reuse **1A Atelier** (`Dark` + `Light`) in `courses/cloud-security-architecture/assets/{style.css,quiz.js}` (matching `bin/build-teach-site.py` asset references), adding reusable prediction-lab callout styles and interactive reveal helpers alongside clipboard `/teach session-handback` and pre-filled GitHub Issue handback controls (`GCherry/teach`). |
| Vocabulary discipline | Strictly honor [`GLOSSARY.md`](../../GLOSSARY.md) (`Course`, `Mission`, `Lesson`, `Reference Sheet`, `Learning Record`, `Session Handback`, `Zone of Proximal Development`) with zero `_Avoid_` terms in prose. |

## Grill

**Recorded:** Dec 5, 2026 03:10:00 PM PST

### Design tree

```text
Zero-Trust Cloud Security Architecture Course (#3)
├── Course Setup (#4) → MISSION.md, RESOURCES.md, NOTES.md, 0001-baseline.md, assets/{style.css,quiz.js}
│   ├── Asset filenames → Must be assets/style.css and assets/quiz.js to match build-teach-site.py (G1)
│   ├── Prediction labs → Shared .callout.prediction CSS + [data-prediction-lab] JS reveal engine (G2)
│   └── Primary URLs → Verified against ChiefGyk3D/Clouds-Against-Humanity main tree via gh api (G3)
├── Phase 1 (#5–#8) → ZTNA, Default-Deny VPC & Tag Firewalls, First-Boot Host Hardening
├── Phase 2 (#9–#13) → OpenTofu Layered Stacks, Spacelift/OPA, Doppler, Break-It CI & Cost-Gate Lab
├── Phase 3 (#14–#17) → STRIDE B1–B8, MITRE ATT&CK & ATLAS AB1–AB5, Attack Surface & DMZ Hardening
├── Phase 4 (#18–#21) → Cross-Boundary Telemetry, Silent-Failure Lab, DLP/Email Auth/Deception Capstone
└── Sequential ZPD Gate → Each Reference Sheet gates its phase's first Lesson; read Learning Records before each Lesson (G4)
```

### Auto-taken (Critical / Low-risk)

| # | Class | Rec | Where applied |
|---|---|---|---|
| G1 | Critical | Name shared **1A Atelier** assets `assets/style.css` and `assets/quiz.js` (not `atelier.*`) because `bin/build-teach-site.py` hardcodes `assets/style.css` and `assets/quiz.js` in rendered Markdown and Course hub shells. | Setup (`#4`) |
| G2 | Low-risk | Fix `.badge-score` font variable (`var(--font-mono)`) and add shared `.callout.prediction` CSS + `[data-prediction-lab]` JS persistence/reveal support in `assets/{style.css,quiz.js}` so all 13 **Lessons** reuse one pattern. | Setup (`#4`) |
| G3 | Critical | Verify every `ChiefGyk3D/Clouds-Against-Humanity` link in `RESOURCES.md` against the live repository tree on `main` via `gh api` (zero unverified URLs). | Setup (`#4`) |
| G4 | Low-risk | Add a focused unit test in `tests/test_build_teach_site.py` proving a newly scaffolded **Course** (without `lessons/` or `reference/` yet) builds cleanly and leaves raw Markdown sources untouched. | Setup (`#4`) |

### Remaining (Other → Open Questions)

_(Tracked in Open Questions #2: per-Lesson pacing adjustments remain driven by each completed **Session Handback** and **Learning Record** as the learner progresses through Phases 1–4.)_

## Wave 0: Course Setup & Durable Plan (`#4`) <!-- serial -->

**Triggered by:** Engineering (Coordinator run) — Dec 5, 2026 03:07:19 PM PST

### Phase 0: Course Scaffolding & Plan Registration (`#4`)

Status: Complete <!-- Not Started | In Progress | Complete | Abandoned -->
**Triggered by:** Engineering (Coordinator run) — Dec 5, 2026 03:07:19 PM PST

**Owned files:** `courses/cloud-security-architecture/{MISSION.md,RESOURCES.md,NOTES.md,learning-records/0001-baseline.md,assets/style.css,assets/quiz.js}`, `plans/cloud-security-architecture.md`, `plans/README.md`, `tests/test_build_teach_site.py`

- [x] Create branch `feature/cloud-security-architecture-setup` off `main` and claim [`GCherry/teach#4`](https://github.com/GCherry/teach/issues/4) (`@GCherry`, `work-started`, kickoff comment).
- [x] Verify `ChiefGyk3D/Clouds-Against-Humanity` default branch (`main`) and primary-source paths via `gh api`.
- [x] Author `courses/cloud-security-architecture/MISSION.md`, `RESOURCES.md`, `NOTES.md`, and `learning-records/0001-baseline.md` using canonical [`GLOSSARY.md`](../../GLOSSARY.md) vocabulary.
- [x] Author shared **1A Atelier** `courses/cloud-security-architecture/assets/style.css` (including `.callout.prediction` styles) and `assets/quiz.js` (theme, drawer, prediction-lab reveal, router, quiz, and clipboard + GitHub Issue **Session Handback**).
- [x] Author `plans/cloud-security-architecture.md` covering Setup + Phases 1–4 (`#3`–`#21`) and register it in `plans/README.md`.
- [x] Add scaffold-only **Course** build test in `tests/test_build_teach_site.py`.
- [x] Run `python3 bin/build-teach-site.py --out dist` and `python3 -m unittest discover -s tests -v`, verify generated `dist/courses/cloud-security-architecture/` output and zero raw Markdown mutations, and sync `- [x]` checkboxes on `#4`.

#### Verification Plan

- `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/courses/cloud-security-architecture/{index,MISSION,RESOURCES,NOTES}.html`, `dist/courses/cloud-security-architecture/learning-records/0001-baseline.html`, `dist/courses/cloud-security-architecture/assets/{style.css,quiz.js}`, and portal card in `dist/index.html` linking `Start / Resume` and `Course Hub` to `courses/cloud-security-architecture/index.html`.
- `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 2 tests in 0.023s`, `OK`), verifying both multi-course link rewriting and newly scaffolded **Course** compilation without raw Markdown mutation.
- Glossary audit (`rg -i` for all `GLOSSARY.md` `_Avoid_` terms across `courses/cloud-security-architecture/*.md`, `learning-records/0001-baseline.md`, and `plans/cloud-security-architecture.md`) → `0` matches (`CLEAN`).

#### Phase Summary

Completed Course Setup (`#4`) on `feature/cloud-security-architecture-setup`: scaffolded `courses/cloud-security-architecture/` (`MISSION.md`, `RESOURCES.md` with verified `ChiefGyk3D/Clouds-Against-Humanity` `main` links, `NOTES.md`, `learning-records/0001-baseline.md`, and shared **1A Atelier** `assets/style.css` + `assets/quiz.js` with prediction-lab and **Session Handback** support), authored and registered `plans/cloud-security-architecture.md` in `plans/README.md`, added a scaffold-stage unit test in `tests/test_build_teach_site.py`, and verified static build + unit tests + zero `_Avoid_` glossary terms. Ready for `Reviewer` fresh read-only `code-review`, then Phase 1 (`#5` Reference Sheet 0001).

## Wave 1: Phase 1 — Zero-Trust Network & Host Hardening (`#5`–`#8`) <!-- serial -->

**Triggered by:** Engineering (Coordinator run) — Dec 5, 2026 03:25:33 PM PST

### Phase 1: Reference Sheet 0001 & Lessons 0001–0003

Status: Complete <!-- Not Started | In Progress | Complete | Abandoned -->
**Triggered by:** Engineering (Coordinator run) — Dec 5, 2026 03:25:33 PM PST
**Owned files (`#5`–`#8`):** `courses/cloud-security-architecture/reference/0001-ztna-firewall-hardening-matrix.html`, `courses/cloud-security-architecture/lessons/{0001-why-ztna-replaces-bastion-and-vpn,0002-default-deny-cloud-networking-and-tag-firewalls,0003-first-boot-host-hardening-and-blast-radius}.html`, `courses/cloud-security-architecture/assets/style.css`, `courses/cloud-security-architecture/assets/quiz.js`, `courses/cloud-security-architecture/RESOURCES.md`, `plans/cloud-security-architecture.md`

- [x] [`#5`](https://github.com/GCherry/teach/issues/5) Author printable **Reference Sheet 0001** (`reference/0001-ztna-firewall-hardening-matrix.html`) covering ZTNA vs. VPN/bastion, default-deny firewall rules, and first-boot host hardening.
- [x] [`#6`](https://github.com/GCherry/teach/issues/6) Author **Lesson 0001** (Why ZTNA Replaces the Bastion & VPN) after reading `learning-records/0001-baseline.md`.
- [x] [`#7`](https://github.com/GCherry/teach/issues/7) Author **Lesson 0002** (Default-Deny Cloud Networking & Tag Firewalls) calibrated against prior **Learning Records** and **Session Handback**.
- [x] [`#8`](https://github.com/GCherry/teach/issues/8) Author **Lesson 0003** (First-Boot Host Hardening & Blast Radius) calibrated against prior **Learning Records** and **Session Handback**.

#### Verification Plan

- **Ref 0001 (`#5`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/courses/cloud-security-architecture/reference/0001-ztna-firewall-hardening-matrix.html`, `dist/courses/cloud-security-architecture/index.html` (clean Reference Sheet link & title, zero `&amp;amp;` double-escaping), `dist/index.html` (`0 Lesson(s) · 1 Reference(s)`), DOM/JS Reference Drawer selector alignment (`id="refDrawer"`, `data-drawer-toggle`, `querySelectorAll("[data-drawer-close]")`), and `24` total links (`12` local, `0` broken). Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 2 tests in 0.020s`, `OK`).
  - Glossary `_Avoid_` audit (`rg -n -i` across `0001-ztna-firewall-hardening-matrix.html` and `RESOURCES.md`) → `0` prose matches (only CSS class names `page-wide` and `page-footer`).
- **Lesson 0001 (`#6`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `23` total links (`16` local, `0` broken), working Reference Drawer (`id="refDrawer"`), ZPD compass rail, prediction lab, 4-scenario Connection-Path Router, 4-question retrieval quiz (equal-length options with spread `1–3` chars, 4/4 unique correct positions `[1, 3, 0, 2]`), and **Session Handback** bar. Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 2 tests in 0.020s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` prose audit across `0001-why-ztna-replaces-bastion-and-vpn.html` → `0` matches.
- **Lesson 0002 (`#7`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `24` total links (`18` local, `0` broken), `0` `&amp;amp;` double-escaping in Course Hub `index.html`, working Reference Drawer (`id="refDrawer"`), ZPD compass rail, east-west prediction lab, 4-packet Packet-Disposition Decision Simulator, 4-question retrieval quiz (equal-length options with spread `0–3` chars, 4/4 unique correct positions `[2, 0, 3, 1]`), and **Session Handback** bar. Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 2 tests in 0.036s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` prose audit across `0002-default-deny-cloud-networking-and-tag-firewalls.html` → `0` matches.
- **Lesson 0003 (`#8`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `27` total links (`20` local, `0` broken), `0` `&amp;amp;` double-escaping in Course Hub `index.html`, working Reference Drawer (`id="refDrawer"`), ZPD compass rail, metadata-lock prediction lab, 4-scenario Predict the Blast Radius drill, 4-question retrieval quiz (equal-length options with spread `2–6` chars, 4/4 unique correct positions `[3, 1, 0, 2]`), and **Session Handback** bar. Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 2 tests in 0.026s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` prose audit across `0003-first-boot-host-hardening-and-blast-radius.html` → `0` matches.

#### Phase Summary

- **Ref 0001 (`#5`) Complete** (merged): authored printable **Reference Sheet 0001** (`courses/cloud-security-architecture/reference/0001-ztna-firewall-hardening-matrix.html`) in **1A Atelier** style (`Dark` + `Light` modes, Reference Drawer, print-ready tables & checklists), aligned Reference Drawer JS/HTML selectors in `assets/quiz.js` and `0001-ztna-firewall-hardening-matrix.html`, hardened `@media print` and `.checklist` styles in `assets/style.css`, and updated `RESOURCES.md` with verified primary-source links.
- **Lesson 0001 (`#6`) Complete** (merged via PR `#25`): authored **Lesson 0001** (`courses/cloud-security-architecture/lessons/0001-why-ztna-replaces-bastion-and-vpn.html`) in **1A Atelier** design (`Dark` + `Light` modes, ZPD compass rail grounded in `learning-records/0001-baseline.md`, Reference Drawer, Prediction Lab, 4-scenario Connection-Path Router, 4-question equal-length retrieval quiz, and **Session Handback** bar) and added NIST SP 800-207 to `RESOURCES.md`.
- **Lesson 0002 (`#7`) Complete** (merged via PR `#26`): authored **Lesson 0002** (`courses/cloud-security-architecture/lessons/0002-default-deny-cloud-networking-and-tag-firewalls.html`) covering public IP vs. NAT economics, VPC vs. stateful cloud firewalls vs. tag-to-tag rules, an east-west Prediction Lab, 4-scenario Packet-Disposition Decision Simulator, 4-question equal-length retrieval quiz, Reference Drawer, and **Session Handback** bar; updated `RESOURCES.md` with verified `Networking-Basics-for-This-Project.md` and `Why-Not-Private-Droplets-Yet.md` links.
- **Lesson 0003 (`#8`) Complete** on `feature/cloud-security-architecture-lesson-0003`: authored **Lesson 0003** (`courses/cloud-security-architecture/lessons/0003-first-boot-host-hardening-and-blast-radius.html`) covering assume-breach defense in depth, first-boot `cloud-init` hardening, `cah-apt-key-check` GPG pinning, opt-in `nftables` host & metadata locks (`do-agent` exemption), asymmetric outbound risk, a metadata-lock Prediction Lab, 4-scenario Predict the Blast Radius drill, 4-question equal-length retrieval quiz, Reference Drawer, and **Session Handback** bar; updated `RESOURCES.md` with verified `First-Hour-on-a-New-System-Updates-and-Baseline.md` and `Patch-Management-and-Automatic-Security-Updates.md` links. **Phase 1 (`#5`–`#8`) is now Complete**, unblocking Phase 2 (`#9` **Reference Sheet 0002**).

## Wave 2: Phase 2 — Security-as-Code, Secrets & CI Gates (`#9`–`#13`) <!-- serial -->

**Triggered by:** Engineering (Coordinator run) — Dec 7, 2026 06:47:51 PM PST

### Phase 2: Reference Sheet 0002 & Lessons 0004–0007

Status: Complete <!-- Not Started | In Progress | Complete | Abandoned -->
**Triggered by:** Engineering (Coordinator run) — Dec 7, 2026 06:47:51 PM PST
**Owned files (`#9`–`#13`):** `courses/cloud-security-architecture/reference/0002-iac-policy-secrets-pipeline.html`, `courses/cloud-security-architecture/lessons/{0004-opentofu-layered-stacks-state-and-drift,0005-spacelift-opa-policies-and-no-local-apply,0006-doppler-secrets-and-zero-credential-repos,0007-break-it-on-purpose-ci-and-cost-gate-lab}.html`, `courses/cloud-security-architecture/assets/style.css`, `courses/cloud-security-architecture/RESOURCES.md`, `courses/cloud-security-architecture/reference/0001-ztna-firewall-hardening-matrix.html`, `courses/cloud-security-architecture/lessons/{0001-why-ztna-replaces-bastion-and-vpn,0002-default-deny-cloud-networking-and-tag-firewalls,0003-first-boot-host-hardening-and-blast-radius}.html`, `plans/cloud-security-architecture.md`

- [x] [`#9`](https://github.com/GCherry/teach/issues/9) Author printable **Reference Sheet 0002** (`reference/0002-iac-policy-secrets-pipeline.html`) (IaC, Policy & Secrets Pipeline Reference).
- [x] [`#10`](https://github.com/GCherry/teach/issues/10) Author **Lesson 0004** (OpenTofu Layered Stacks, State & Drift).
- [x] [`#11`](https://github.com/GCherry/teach/issues/11) Author **Lesson 0005** (Spacelift, OPA Policies & No-Local-Apply).
- [x] [`#12`](https://github.com/GCherry/teach/issues/12) Author **Lesson 0006** (Doppler Secrets & Zero-Credential Repos).
- [x] [`#13`](https://github.com/GCherry/teach/issues/13) Author **Lesson 0007** (Break-It-on-Purpose CI & Cost-Gate Lab).

#### Verification Plan

- **Ref 0002 (`#9`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`3 Lesson(s) · 2 Reference(s)`), `0` `&amp;amp;` double-escaping, and `0` broken local links across `index.html` (`14/14`), `Ref 0001` (`14/14`), `Ref 0002` (`15/15` local, `29` total), `Lesson 0001` (`17/17`), `Lesson 0002` (`19/19`), and `Lesson 0003` (`21/21`). Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 2 tests in 0.031s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` prose audit (`rg -n -i` across `0002-iac-policy-secrets-pipeline.html` and `RESOURCES.md`) → `0` prose violations (only CSS classes `page-wide`/`page-footer`, `POST-MERGE`, and Rego keyword `<code>track</code>`).
- **Lesson 0004 (`#10`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`4 Lesson(s) · 2 Reference(s)`), `0` `&amp;amp;` double-escaping in Course Hub `index.html`, and `0` broken local links across `Lesson 0004` (`20/20` local, `25` total), `Ref 0002` (`15/15` local, `29` total), and `index.html` (`14/14` local). Verified 4-plan Plan-Diff Reviewer Drill, Prediction Lab, Reference Drawer (`id="refDrawer"`), **Session Handback** bar, and 4-question retrieval quiz (equal-length options with spread `2–3` chars, 4/4 unique correct positions `[2, 0, 3, 1]`). Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 2 tests in 0.012s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` prose audit (`rg -n -i` across `0004-opentofu-layered-stacks-state-and-drift.html` and `RESOURCES.md`) → `0` prose violations (only HTML attributes `notes-area`, `data-ok-note`, `data-handback-notes`, and upstream URL paths `OpenTofu-Stacks-and-Modules.md` / `modules/`).
- **Lesson 0005 (`#11`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`5 Lesson(s) · 2 Reference(s)`), `0` `&amp;amp;` double-escaping in Course Hub `index.html`, `24/24` local links valid (`33` total, `0` broken), all `28` `data-*` hooks plus `railScore`/`refDrawer`, 4-event Policy-Gate Predictor (`router_spreads=[1, 0, 0]`, 4/4 unique expected values per column), and 4-question retrieval quiz (`quiz_spreads=[1, 2, 2, 1]`, 4/4 unique correct positions `[1, 3, 0, 2]`). Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 2 tests in 0.024s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` prose audit (`rg -n -i` across `0005-spacelift-opa-policies-and-no-local-apply.html` and `RESOURCES.md`) → `0` prose violations (only literal Rego keyword `track`, HTML attribute `data-ok-note`, and resource address `module.vpc.digitalocean_vpc.this`).
- **Lesson 0006 (`#12`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`6 Lesson(s) · 2 Reference(s)`), `0` `&amp;amp;` double-escaping in Course Hub `index.html`, `209` local links checked (`0` broken), Prediction Lab (`l0006-pred-leak-response`), 4-value Value-Placement Classifier (`router_spreads={0: 2, 1: 0}`, 4/4 unique expected values per column), and 4-question retrieval quiz (`quiz_spreads=[1, 2, 0, 0]`, 4/4 unique correct positions `[2, 0, 3, 1]`). Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 2 tests in 0.012s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` prose audit (`rg -n -i` across `0006-doppler-secrets-and-zero-credential-repos.html`) → `0` prose violations (only HTML attributes `notes-area`, `data-ok-note`, `data-handback-notes`, verb `notes`, and literal Git term `local Git logs`).
- **Lesson 0007 (`#13`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`7 Lesson(s) · 2 Reference(s)`), `0` `&amp;amp;` double-escaping in Course Hub `index.html`, `237` local links checked (`0` broken), 4 persisted Prediction-First Lab Worksheet cards (`l0007-lab-firewall`, `l0007-lab-vpc`, `l0007-lab-opa`, `l0007-lab-cost`), 4-breakage Failure-Diagnosis Matcher (`router_spreads={0: 0, 1: 0, 2: 0}`, 4/4 unique expected values per column), and 4-question retrieval quiz (`quiz_spreads=[1, 1, 1, 0]`, 4/4 unique correct positions `[1, 3, 0, 2]`). Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 2 tests in 0.013s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` prose audit (`rg -n -i` across `0007-break-it-on-purpose-ci-and-cost-gate-lab.html`) → `0` prose violations (only HTML attributes `notes-area`, `data-ok-note`, and `data-handback-notes`).

#### Phase Summary

- **Ref 0002 (`#9`) Complete** (merged via PR `#28`): authored printable **Reference Sheet 0002** (`courses/cloud-security-architecture/reference/0002-iac-policy-secrets-pipeline.html`) in **1A Atelier** style (`Dark` + `Light` modes, Reference Drawer, print-ready inline SVG control-plane diagram showing the zero-credential-leakage PR → CI → Spacelift → Doppler → Cloud trust boundary, layered OpenTofu stack matrix `00-foundation` through `50-edge` + `stacks/aws/{00,10}`, before-merge vs. before-apply CI/OPA/cost-gate lookup table, Doppler `doppler-env.sh` 5-step contract, 90-day rotation cadence, and local `$0` verification commands); added high-contrast light-ink `@media print` SVG CSS variables in `assets/style.css`; recorded verified primary-source citations in `RESOURCES.md`; and updated shared top-bar navigation and Reference Drawer links across `Ref 0001` and `Lessons 0001–0003`. Unblocks `#10` (**Lesson 0004**).
- **Lesson 0004 (`#10`) Complete** (merged via PR `#31`): authored **Lesson 0004** (`courses/cloud-security-architecture/lessons/0004-opentofu-layered-stacks-state-and-drift.html`) in **1A Atelier** design (`Dark` + `Light` modes, ZPD compass rail grounded in `learning-records/0001-baseline.md`, Reference Drawer, inline SVG layered-stack & narrow `TF_VAR_*` output diagram, Rename & `count` Index-Shift Prediction Lab, 4-plan Plan-Diff Reviewer Drill covering in-place updates, force-new rename replacements, out-of-band console TCP 22 drift, and stale saved plans, 4-question equal-length retrieval quiz, and **Session Handback** bar); added verified `Build-and-Destroy-Stack-Per-Service.md` citation in `RESOURCES.md`; and linked **Lesson 0004** in `Ref 0002`'s footer. Unblocks `#11` (**Lesson 0005**).
- **Lesson 0005 (`#11`) Complete** (merged via PR `#32`): authored **Lesson 0005** (`courses/cloud-security-architecture/lessons/0005-spacelift-opa-policies-and-no-local-apply.html`) in **1A Atelier** design (`Dark` + `Light` modes, ZPD compass rail grounded in `learning-records/0001-baseline.md`, Reference Drawer, inline SVG pre-merge vs. tracked Spacelift trust-boundary diagram, no-local-apply and GitHub Actions anti-patterns, `push.rego` trigger/complement/paid-tier rules, `plan.rego` 5 fail-closed guard families with stack-ID-keyed allowlists, Variant C dual-connector `cloud-init` Prediction Lab, 4-event Policy-Gate Predictor, 4-question equal-length retrieval quiz, and **Session Handback** bar); expanded `RESOURCES.md` with verified `From-Commit-to-Pipeline.md`, `Trace-One-Change-End-to-End.md`, `.spacelift/config.yml`, `plan_test.rego`, and `push_test.rego` links. Unblocks `#12` (**Lesson 0006**).
- **Lesson 0006 (`#12`) Complete** (merged via PR `#33`): authored **Lesson 0006** (`courses/cloud-security-architecture/lessons/0006-doppler-secrets-and-zero-credential-repos.html`) in **1A Atelier** design (`Dark` + `Light` modes, ZPD compass rail grounded in `learning-records/0001-baseline.md`, Reference Drawer, accessible 5-home value-placement boundary matrix, inline SVG Doppler `prd` → `cah-doppler` → `doppler-env.sh` 5-step POSIX hook diagram, read-only token & residual-secret analysis, 90-day rotation ergonomics, `.env` hygiene triplet, `identifier_check.py` vs. Gitleaks comparison, forced-`.env` / leaked-token Prediction Lab, 4-row Value-Placement Classifier, 4-question equal-length retrieval quiz, and **Session Handback** bar); expanded `RESOURCES.md` with verified `Variables-Tfvars-and-Secrets.md` and `Secrets-From-Day-One` Parts 1–2 links. Unblocks `#13` (**Lesson 0007**).
- **Lesson 0007 (`#13`) Complete** (merged via PR `#34`): authored **Lesson 0007** (`courses/cloud-security-architecture/lessons/0007-break-it-on-purpose-ci-and-cost-gate-lab.html`) in **1A Atelier** design (`Dark` + `Light` modes, ZPD compass rail grounded in `learning-records/0001-baseline.md`, Reference Drawer, inline SVG predict-break-verify-restore loop, wrong-reason crash / `skip` / fail-closed allowlist analysis, bonus Lab 5 `mainline` prefix trap, 4 persisted Prediction-First Lab Worksheet cards covering firewall, VPC CIDR regex, OPA `push.rego` `null` truthiness, and cost gate / `$30/mo` ceiling, 4-breakage Failure-Diagnosis Matcher, 4-question equal-length retrieval quiz, and **Session Handback** bar); expanded `RESOURCES.md` with verified `How-Money-Works-in-the-Cloud.md` and `tests/test_doppler_env.py` links. **Phase 2 (`#9`–`#13`) is now Complete**, unblocking Phase 3 (`#14` **Reference Sheet 0003**).

## Wave 3: Phase 3 — Threat Modeling & Attack Surface (`#14`–`#17`) <!-- serial -->

**Triggered by:** Engineering (Coordinator run) — Dec 28, 2026 06:54 AM PST

### Phase 3: Reference Sheet 0003 & Lessons 0008–0010

Status: Complete <!-- Not Started | In Progress | Complete | Abandoned -->
**Triggered by:** Engineering (Coordinator run) — Dec 28, 2026 06:54 AM PST
**Owned files (`#14`–`#17`):** `bin/build-teach-site.py`, `tests/test_build_teach_site.py`, `courses/cloud-security-architecture/reference/0003-stride-attack-atlas-boundary-checklist.html`, `courses/cloud-security-architecture/reference/{0001-ztna-firewall-hardening-matrix,0002-iac-policy-secrets-pipeline}.html`, `courses/cloud-security-architecture/lessons/000{1,2,3,4,5,6,7,8,9}-*.html`, `courses/cloud-security-architecture/lessons/0010-attack-surface-mapping-and-dmz-hardening.html`, `courses/cloud-security-architecture/RESOURCES.md`, `plans/cloud-security-architecture.md`

- [x] [`#14`](https://github.com/GCherry/teach/issues/14) Author printable **Reference Sheet 0003** (STRIDE, ATT&CK & ATLAS Boundary Checklist).
- [x] [`#15`](https://github.com/GCherry/teach/issues/15) Author **Lesson 0008** (Trust Boundaries & STRIDE on Real Infra).
- [x] [`#16`](https://github.com/GCherry/teach/issues/16) Author **Lesson 0009** (Attacker Lens: MITRE ATT&CK & MITRE ATLAS).
- [x] [`#17`](https://github.com/GCherry/teach/issues/17) Author **Lesson 0010** (Attack Surface Mapping & DMZ Hardening).

#### Verification Plan

- **Ref 0003 (`#14`) — Complete:**
  - TDD Red-Green bugfix in `bin/build-teach-site.py` (`html.unescape(...)` in `_extract_html_title()`) + `test_html_title_with_entity_does_not_double_escape` in `tests/test_build_teach_site.py` (failed red on `ATT&amp;amp;CK`, then green after 1-line fix).
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`7 Lesson(s) · 3 Reference(s)`), `dist/courses/cloud-security-architecture/index.html` contains clean `STRIDE, MITRE ATT&amp;CK, and MITRE ATLAS Boundary Checklist` (`0` `&amp;amp;`), `278` local links checked (`0` broken), and `9/9` prior Course HTML files link `Ref 0003` in both top nav and `#refDrawer`. Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 3 tests in 0.019s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` prose audit (`rg -n -i` across `0003-stride-attack-atlas-boundary-checklist.html`) → `0` prose violations (only CSS classes `page-wide`/`page-footer`, literal Rego keyword `track`, `log-agent`/`cah-log-shipping-firstboot`, and `post-push`).
- **Lesson 0008 (`#15`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`8 Lesson(s) · 3 Reference(s)`), `0` `&amp;amp;` in Course Hub `index.html`, `309` local links checked (`0` broken), `0` bare `&` in `Ref 0003` and `Lesson 0008`, Prediction Lab (`l0008-pred-vendor-boundary`), 4-scenario Threat-Status Auditor (`router_spreads={0: 0, 1: 0, 2: 0}`, 4/4 unique expected values per column), and 4-question retrieval quiz (`quiz_spreads=[0, 2, 1, 2]`, 4/4 unique correct positions `[2, 0, 3, 1]`). Reconciled exact upstream counts after Reviewer Round 1 (`13 Mitigated` [3 secondary `UNVERIFIED:`], `34 Open` [`17` mentioning `unverified` / `7` exact `UNVERIFIED:`, `2` starting `Accepted` / `9` total, `15` remaining], `push_test.rego`: `24` tests). Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 3 tests in 0.018s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` prose audit (`rg -n -i` across `0008-trust-boundaries-and-stride-on-real-infra.html`) → `0` prose violations (only HTML attributes `notes-area`, `data-ok-note`, and `data-handback-notes`).
- **Lesson 0009 (`#16`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`9 Lesson(s) · 3 Reference(s)`), `dist/courses/cloud-security-architecture/index.html` contains clean `Attacker Lens: MITRE ATT&amp;CK and MITRE ATLAS` (`0` `&amp;amp;`), `0` bare `&` across `Ref 0003`, `Lesson 0008`, and `Lesson 0009`, `340` CSA / `518` portal local links checked (`0` broken), full nav (`Lessons 0001–0008` + `Ref 0001–0003`), Prediction Lab (`l0009-pred-injection-and-drift`), 4-scenario Attack-Path Mapper (`router_spreads={0: 0, 1: 0, 2: 0}`, 4/4 unique expected values per column), and 4-question retrieval quiz (`quiz_spreads=[1, 2, 1, 1]`, 4/4 unique correct positions `[1, 3, 0, 2]`, `data-rationale` on all 16 options). Verified ATT&CK `v20.0` (`41` threats: `13 Mitigated`, `28 Open`; `30` reference entries; `T1078.004`, `T1685.002`, `T1578.002`), Navigator format `4.5`, and ATLAS `v2026.09` (`12` threats: `2 Mitigated`, `10 Open`; `21` reference entries) against live `ChiefGyk3D/Clouds-Against-Humanity` JSONs. Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 3 tests in 0.014s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` visible-prose audit across `0009-attacker-lens-mitre-attack-and-mitre-atlas.html` → `0` misuse violations (only literal MITRE titles `T1562.008 Disable or Modify Cloud Logs` / `T1685.002 Disable or Modify Cloud Log`, `post-push`, verb `post` in Scenario B/placeholder, verb `note` in Q1 rationale, and `host log` in Q1 distractor).
- **Lesson 0010 (`#17`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`10 Lesson(s) · 3 Reference(s)`), `dist/courses/cloud-security-architecture/index.html` contains clean `Attack Surface Mapping &amp; DMZ Hardening` (`0` `&amp;amp;`), `0` bare `&` across all Lessons `0001–0010` and `Ref 0003`, `373` CSA / `551` portal local links checked (`0` broken), full nav (`Lessons 0001–0009` + `Ref 0001–0003`), Prediction Lab (`l0010-pred-port-move-dmz`), 4-scenario Attack-Surface Shrinker Drill (`router_spreads={0: 0, 1: 0, 2: 0}`, 4/4 unique expected values per column), and 4-question retrieval quiz (`quiz_spreads=[0, 1, 1, 2]`, 4/4 unique correct positions `[3, 1, 0, 2]`, `data-rationale` on all 16 options). Verified all `ChiefGyk3D/Clouds-Against-Humanity` `main` paths (`scripts/zero_ports_check.py`, `tests/test_ipv6_closed.py`, `tests/test_edge_stack.py`, `stacks/50-edge`, `modules/edge-host`, `modules/edge-host/reboot-slots.json`, `stacks/10-access/main.tf`). Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 3 tests in 0.011s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` visible-prose audit across `0010-attack-surface-mapping-and-dmz-hardening.html` → `0` hits (`CLEAN`).

#### Phase Summary

- **Ref 0003 (`#14`) Complete** (merged via PR `#35`): fixed HTML-entity double-escaping in `bin/build-teach-site.py` (`_extract_html_title()`) with TDD regression test; authored printable **Reference Sheet 0003** (`courses/cloud-security-architecture/reference/0003-stride-attack-atlas-boundary-checklist.html`) in **1A Atelier** style (`Dark` + `Light` + `@media print`, theme-safe inline SVG three-plane map, accessible tables indexing `B1–B8`, `SB1–SB5`, and `AB1–AB5` with controls and `UNVERIFIED:` limits, side-by-side STRIDE vs. MITRE ATT&CK v20.0 vs. MITRE ATLAS v2026.09 guide, `Mitigated`/`Open`/`UNVERIFIED:` evidence rigor, and local `$0` Threat Dragon verification rules); updated shared top nav and `#refDrawer` links across all `9` prior Course HTML files (`Ref 0001–0002`, `Lessons 0001–0007`); and expanded `RESOURCES.md` Phase 3 citations with `stage2`, `framework-reference.json`, `attack-navigator-layer.json`, `Threat-Dragon-Exercise.md`, and `Threat-Model-Exercise.md`. Unblocks `#15` (**Lesson 0008**).
- **Lesson 0008 (`#15`) Complete** (merged via PR `#36`): authored **Lesson 0008** (`courses/cloud-security-architecture/lessons/0008-trust-boundaries-and-stride-on-real-infra.html`) in **1A Atelier** design (`Dark` + `Light` modes, ZPD compass rail grounded in `learning-records/0001-baseline.md` with no prior Session Handback issues, Reference Drawer, 8 assets & `A1–A4` attacker positions, Threat Dragon 14-element/22-flow/`B1–B8` geometry, theme-safe inline SVG separating repo-provable `B1–B2` from vendor-console `UNVERIFIED:` `B3–B8`, 47-threat evidence-status breakdown table [`13 Mitigated` incl. `3` secondary `UNVERIFIED:`, `34 Open` = `17` mentioning `unverified` (`7` exact `UNVERIFIED:`) + `2` starting `"Accepted"` (`9` total) + `15` remaining], Prediction Lab, 4-scenario Threat-Status Auditor, 4-question equal-length retrieval quiz, and **Session Handback** bar); fixed bare `&` in `Ref 0003` line 258 `aria-label` (`ATT&amp;CK`) and linked **Lesson 0008** in `Ref 0003`'s footer; and added verified `scripts/threat_dragon_layout.py` and `tests/test_threat_dragon_model.py` links to `RESOURCES.md`. Unblocks `#16` (**Lesson 0009**).
- **Lesson 0009 (`#16`) Complete** (merged via PR `#37`): authored **Lesson 0009** (`courses/cloud-security-architecture/lessons/0009-attacker-lens-mitre-attack-and-mitre-atlas.html`) in **1A Atelier** design (`Dark` + `Light` modes, full prior-Lesson nav `0001–0008`, `Ref 0001–0003`, ZPD compass rail grounded in `learning-records/0001-baseline.md`, Reference Drawer, accessible `AB1–AB5` AI-workflow table, theme-safe dual-lane inline SVG mapping ATT&CK `v20.0` cloud/CI paths against ATLAS `v2026.09` AI-agent paths, `T1562.008` → `T1685.002` version-pinning rule, Prediction Lab, 4-scenario Attack-Path Mapper, 4-question equal-length retrieval quiz, and **Session Handback** bar); added verified `tests/test_threat_frameworks.py` citation in `RESOURCES.md`. Unblocks `#17` (**Lesson 0010**).
- **Lesson 0010 (`#17`) Complete** (merged via PR `#38`): authored **Lesson 0010** (`courses/cloud-security-architecture/lessons/0010-attack-surface-mapping-and-dmz-hardening.html`) in **1A Atelier** design (`Dark` + `Light` modes, full prior-Lesson nav `0001–0009`, `Ref 0001–0003`, ZPD compass rail grounded in `learning-records/0001-baseline.md`, Reference Drawer, `list → shrink → measure` across 6+1 categories including `169.254.169.254` and `tests/test_ipv6_closed.py`, port-move rule/`door.py`, `scripts/zero_ports_check.py` API-only discovery & exit-code limits, unmodeled connector outbound egress `TCP 30000–31000` + `UDP 1–65535`, accessible comparison table contrasting `stacks/10-access` vs. disabled `stacks/50-edge` + `modules/edge-host` [zero SSH, `#248`, `inet cah_host`, untested `inet cah_metadata`, 3 OS packages, staggered `01:00–03:00` ET reboots, Reticulum rate-cap blocker, write-only relay design, alert vs. noise rules], theme-safe inline SVG, Prediction Lab, 4-scenario Attack-Surface Shrinker Drill, 4-question equal-length retrieval quiz, and **Session Handback** bar); expanded `RESOURCES.md` Phase 3 Attack Surface citations with verified `main` links. **Phase 3 (`#14`–`#17`) is now Complete**, unblocking Phase 4 (`#18` **Reference Sheet 0004**).

## Wave 4: Phase 4 — Cross-Boundary Telemetry & Defensive Labs (`#18`–`#21`) <!-- serial -->

**Triggered by:** Engineering (Coordinator run) — Dec 28, 2026 04:08 PM PST

### Phase 4: Reference Sheet 0004 & Lessons 0011–0013

Status: Complete <!-- Not Started | In Progress | Complete | Abandoned -->
**Triggered by:** Engineering (Coordinator run) — Dec 28, 2026 04:08 PM PST
**Owned files (`#18`–`#21`):** `courses/cloud-security-architecture/reference/0004-detection-telemetry-and-defensive-ops-runbook.html`, `courses/cloud-security-architecture/reference/{0001-ztna-firewall-hardening-matrix,0002-iac-policy-secrets-pipeline,0003-stride-attack-atlas-boundary-checklist}.html`, `courses/cloud-security-architecture/lessons/00{01,02,03,04,05,06,07,08,09,10,11,12,13}-*.html`, `courses/cloud-security-architecture/RESOURCES.md`, `plans/archive/cloud-security-architecture.md`, `plans/README.md`, `plans/archive/README.md`

- [x] [`#18`](https://github.com/GCherry/teach/issues/18) Author printable **Reference Sheet 0004** (Detection, Telemetry & Defensive Ops Runbook).
- [x] [`#19`](https://github.com/GCherry/teach/issues/19) Author **Lesson 0011** (Telemetry Across the Trust Boundary).
- [x] [`#20`](https://github.com/GCherry/teach/issues/20) Author **Lesson 0012** (Multi-Site Monitoring & Silent-Failure Lab).
- [x] [`#21`](https://github.com/GCherry/teach/issues/21) Author **Lesson 0013** (Cross-Tenant DLP, Email Auth & Deception Capstone, including optional live-cloud replication checklist).

#### Verification Plan

- **Ref 0004 (`#18`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`10 Lesson(s) · 4 Reference(s)`), `dist/courses/cloud-security-architecture/index.html` contains clean `Detection, Telemetry, and Defensive Ops Runbook` (`0` `&amp;amp;`), `0` bare `&` across all `14` Course HTML files (standard HTML entities `&amp;`, `&lt;`, `&gt;`, `&le;`, `&ge;`), `425` CSA / `603` portal local links checked (`0` broken), and `13/13` prior Course HTML files link `Ref 0004` (`>= 2` links each in top nav + `#refDrawer`, plus footers of `Ref 0001–0003`). Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 3 tests in 0.015s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` visible-prose audit across `0004-detection-telemetry-and-defensive-ops-runbook.html` → `0` Teach-domain misuse violations (only literal technical terms `severity: page`, `post-pull`, `Tracked Run`, and `log`/`logs`).
- **Lesson 0011 (`#19`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`11 Lesson(s) · 4 Reference(s)`), `dist/courses/cloud-security-architecture/index.html` contains clean `Telemetry Across the Trust Boundary` (`0` `&amp;amp;`), `0` bare `&` across all `15` Course HTML files, `460` CSA / `638` portal local links checked (`0` broken), full nav (`Lessons 0001–0010` + `Ref 0001–0004`), Prediction Lab (`l0011-pred-site-rename-and-drift`), 4-scenario Trust-Boundary Telemetry Router (`router_spreads={0: 0, 1: 0, 2: 0}`, 4/4 unique expected values per column), and 4-question retrieval quiz (`quiz_spreads=[3, 0, 2, 1]`, 4/4 unique correct positions `[2, 0, 3, 1]`, `data-rationale` on all 16 options). Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 3 tests in 0.013s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` visible-prose audit across `0011-telemetry-across-the-trust-boundary.html` → `0` Teach-domain misuse violations (only verb `track` and technical terms `deny+log`, `cah-log-shipping-firstboot`, `log`).
- **Lesson 0012 (`#20`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`12 Lesson(s) · 4 Reference(s)`), `dist/courses/cloud-security-architecture/index.html` contains clean `Multi-Site Monitoring &amp; Silent-Failure Lab` (`0` `&amp;amp;`), `0` bare `&` across all `16` Course HTML files, `496` CSA / `674` portal local links checked (`0` broken), full nav (`Lessons 0001–0011` + `Ref 0001–0004`), Prediction-First Lab (`l0012-pred-silent-site-lab`), 4-scenario Silent-Failure Diagnostic Drill (`router_spreads={0: 0, 1: 0, 2: 0}`, 4/4 unique expected values per column), and 4-question retrieval quiz (`quiz_spreads=[0, 2, 0, 1]`, 4/4 unique correct positions `[1, 3, 0, 2]`, `data-rationale` on all 16 options). Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 3 tests in 0.014s`, `OK`), confirming raw Markdown sources untouched.
  - Glossary `_Avoid_` visible-prose audit across `0012-multi-site-monitoring-and-silent-failure-lab.html` → `0` Teach-domain misuse violations (only literal `severity: page` in PromQL comment).
- **Lesson 0013 (`#21`), Spec (`#3`), & Plan-Index Cleanup (`#29`) — Complete:**
  - `python3 bin/build-teach-site.py --out dist` → `exit code 0` (`Built Teach portal with 3 course(s) into dist`). Verified `dist/index.html` (`13 Lesson(s) · 4 Reference(s)`), `dist/courses/cloud-security-architecture/index.html` contains clean `Cross-Tenant DLP, Email Auth &amp; Deception Capstone` (`0` `&amp;amp;`), `0` bare `&` across all `17` Course HTML files, `539` CSA / `717` portal local links checked (`0` broken), full nav (`Lessons 0001–0013` + `Ref 0001–0004`), Prediction-First Lab (`l0013-pred-capstone-triage`), 4-scenario Multi-Domain Capstone Triage Challenge (`router_spreads={0: 0, 1: 0, 2: 0}`, 4/4 unique expected values per column, `0` trailing periods), and 4-question cumulative retrieval quiz (`quiz_spreads=[1, 2, 1, 2]`, 4/4 unique correct positions `[3, 0, 2, 1]`, `16/16` `data-rationale`, `0` unescaped `<`/`>` inside `data-*` attributes). Removed `dist/` afterward.
  - `python3 -m unittest discover -s tests -v` → `exit code 0` (`Ran 3 tests in 0.017s`, `OK`), confirming raw Markdown sources (`MISSION.md`, `NOTES.md`, `learning-records/0001-baseline.md`) untouched.
  - Glossary `_Avoid_` visible-prose audit across `0013-cross-tenant-dlp-email-auth-and-deception-capstone.html` → `0` Teach-domain misuse violations (only `Standards Track RFC 9989`, English verb `note`, literal `mail logs`/`raw logs`, and OpenTofu `module.*` addresses).
  - Plan archival check: `plans/cloud-security-architecture.md` removed via `git mv` to `plans/archive/cloud-security-architecture.md`; internal `../../` links resolve; `plans/README.md` cleared of stale `#4` / `feature/cloud-security-architecture-setup` row with maintenance rule added (`#29`).
  - Reviewer L2 Round 1 (`afbc5e3`) passed Axis 1 and flagged this Final Recap `Weak Verification Evidence` gap (fixed below, plus `line 75` `#1` → `#2`, `0013:230` runnable `doctl` loop, `0013:455` Q2 phrasing, and `0013:465` en dash) prior to Round 2 and Planner T4 Acceptance Check.

#### Phase Summary

- **Ref 0004 (`#18`) Complete** (merged via PR `#39`): authored printable **Reference Sheet 0004** (`courses/cloud-security-architecture/reference/0004-detection-telemetry-and-defensive-ops-runbook.html`) in **1A Atelier** style (`Dark` + `Light` + `@media print`, theme-safe inline SVG `SB1–SB5` pull-vs-push diagram with generous spacing, Stage 2 Threat Dragon `15`-threat summary [`3 Mitigated`, `12 Open`], silent-site `absent()`/`cah_expected_targets`/`CloudSiteSilent`/`CloudSiteDegraded` heuristics + Wazuh silent-break checklist, `SPF`/`DKIM`/`DMARC` RFC 9989 + `ARC`/`MTA-STS` decision matrix, 8 safety & legal minimums for deception/canaries, and local `$0` verification commands); cross-linked `Ref 0004` across all `13` prior Course HTML files (`Ref 0001–0003` + `Lessons 0001–0010`); and expanded `RESOURCES.md` Phase 4 citations with verified `main` links. Unblocks `#19` (**Lesson 0011**).
- **Lesson 0011 (`#19`) Complete** (merged via PR `#40`): authored **Lesson 0011** (`courses/cloud-security-architecture/lessons/0011-telemetry-across-the-trust-boundary.html`) in **1A Atelier** design (`Dark` + `Light` modes, full prior-Lesson nav `0001–0010`, `Ref 0001–0004`, ZPD compass rail grounded in `learning-records/0001-baseline.md`, Reference Drawer, logs vs. metrics vs. traces vs. alerts table, NOC/SOC/SIEM & 7 telemetry costs, pull-vs-push `SB1–SB5` inline SVG, one-port ≠ read-only rule, home FW rules 1–3 with 4 negative + 1 positive checks, `resource_key` vs. `site_name` multi-site split, Stage 2 `15`-threat open risks + `pipeline.py` silent format drift / 1h clock skew, Prediction Lab, 4-scenario Trust-Boundary Telemetry Router, 4-question equal-length retrieval quiz, and **Session Handback** bar); linked **Lesson 0011** in `Ref 0004`'s footer; and expanded `RESOURCES.md` Phase 4 citations with verified `main` links. Unblocks `#20` (**Lesson 0012**).
- **Lesson 0012 (`#20`) Complete** (merged via PR `#41`): authored **Lesson 0012** (`courses/cloud-security-architecture/lessons/0012-multi-site-monitoring-and-silent-failure-lab.html`) in **1A Atelier** design (`Dark` + `Light` modes, full prior-Lesson nav `0001–0011`, `Ref 0001–0004`, ZPD compass rail grounded in `learning-records/0001-baseline.md`, Reference Drawer, operator dashboard literacy & 3 silent traps, accessible table of the 3 shipped dashboards [`cah_sites_overview.json`, `cah_droplet_health.json`, `cah_wazuh_agents.json`], `labs/demo-monitoring` `$0` stack + `absent()` failure analysis + `CloudSiteSilent`/`CloudSiteDegraded` PromQL rules & `promtool` guard, theme-safe inline SVG, Prediction-First Lab Worksheet [`30s` vs. `90s`], 4-scenario Silent-Failure Diagnostic Drill, 4-question equal-length retrieval quiz, and **Session Handback** bar); expanded `RESOURCES.md` Phase 4 Demo Monitoring citations with verified `main` links. Unblocks `#21` (**Lesson 0013 Capstone**).
- **Lesson 0013 (`#21`) Complete** on `feature/cloud-security-architecture-lesson-0013`: authored capstone **Lesson 0013** (`courses/cloud-security-architecture/lessons/0013-cross-tenant-dlp-email-auth-and-deception-capstone.html`) in **1A Atelier** design (`Dark` + `Light` modes, full nav `0001–0013` + `Ref 0001–0004`, ZPD compass rail grounded in `NOTES.md` and `0001-baseline.md`, Reference Drawer, accessible 3-pillar matrix, cross-tenant DLP `moto 5.2.4` / `rclone v1.60.1` / legal-hold / `Twingate != DLP`, offline email auth `RFC 9989` / `dkimlite.py` / `mailauth.py` / `triage.py` / `dmarc_report.py` XXE refusal / SEG Enhanced Filtering vs. API, 8 deception safety minimums, theme-safe inline SVG, strictly optional Stage `0–1` live build & reverse-order `$0` teardown checklist, Prediction-First Lab, 4-scenario Multi-Domain Capstone Triage Challenge, 4-question cumulative retrieval quiz, and final **Course** **Session Handback** bar); expanded `RESOURCES.md` Phase 4 capstone citations with verified `main` links; resolved Open Question #2; completed Final Recap & Deployment Plan; archived this plan to `plans/archive/cloud-security-architecture.md`; and updated `plans/README.md` (`#29`) and `plans/archive/README.md`. **All Phases (Setup + Phases 1–4) are now Complete.**

## Final Recap

- **Scope delivered:** Complete **Zero-Trust Cloud Security Architecture** **Course** in `courses/cloud-security-architecture/` grounded in `ChiefGyk3D/Clouds-Against-Humanity` (`main`) under a strict `$0` local-first lab policy — **4 printable Reference Sheets** (`0001`–`0004`), **13 interactive Lessons** (`0001`–`0013`), `MISSION.md`, `RESOURCES.md`, `NOTES.md`, `learning-records/0001-baseline.md`, and shared **1A Atelier** assets (`assets/style.css`, `assets/quiz.js`).
- **Engineering fix included:** TDD regression test + `html.unescape()` fix in `bin/build-teach-site.py` (`_extract_html_title()`) preventing `&amp;amp;` double-escaping in Course Hub titles (PR `#35`).
- **Issues & PRs closed:** Spec [`#3`](https://github.com/GCherry/teach/issues/3), Setup [`#4`](https://github.com/GCherry/teach/issues/4) (`PR #23`), Phase 1 [`#5`–`#8`](https://github.com/GCherry/teach/issues/5) (`PR #24–#27`), Phase 2 [`#9`–`#13`](https://github.com/GCherry/teach/issues/9) (`PR #28`, `#31–#34`), Phase 3 [`#14`–`#17`](https://github.com/GCherry/teach/issues/14) (`PR #35–#38`), Phase 4 [`#18`–`#21`](https://github.com/GCherry/teach/issues/18) (`PR #39–#41` + final Lesson 0013 archival PR), and stale plan-index cleanup [`#29`](https://github.com/GCherry/teach/issues/29).
- **Quality & verification bar:** Every unit passed static build (`dist/`), `unittest` suite (`3/3` final in `0.017s`), zero broken local links (`539` CSA / `717` portal at close), zero bare `&` across all `17` Course HTML files, quiz/router option spreads `<= 4` chars on Lessons `0001–0002` and Phases `2–4` (`2–6` chars on Lesson `0003`), varied answer indices, and canonical `GLOSSARY.md` prose discipline. PRs `#33–#41` completed independent read-only `Reviewer` checks (with formal `Planner T4 Acceptance Check` recorded on `#15–#20`); `#21`'s `Reviewer L2` Round 2 and `Planner T4 Acceptance Check` verdicts gate merge on the final archival PR and are logged in its `## Code Review Summary`.
- **Follow-up items left separate:** `#22` (automated `bin/validate-courses.py` CI gate, `needs-triage` / `Risk: High`) and `#30` (`project-profile.md`, blocked by `GCherry/chill-hq#88` and `#86`) remain open and out of scope for this **Course** plan.

## Deployment Plan

- **Runtime / Hosting:** Zero-cost static GitHub Pages deployment via `.github/workflows/deploy-pages.yml` (`actions/deploy-pages`) publishing `dist/` to `https://gcherry.github.io/teach/` (specifically `courses/cloud-security-architecture/index.html` and all `4` **Reference Sheets** + `13` **Lessons**).
- **Pre-merge checks:** PR workflow runs `python3 bin/build-teach-site.py --out dist` and `python3 -m unittest discover -s tests` (must pass before squash merge).
- **Post-merge verification:** Confirm `Deploy Teach to GitHub Pages` run on `main` reaches `conclusion: success`, `#21`/`#3`/`#29` close cleanly with `work-started` stripped, and merged feature branch is pruned locally and remotely.
- **Rollback:** Standard two-way door — `git revert <merge-commit>` on `main` triggers GitHub Pages redeploy cleanly; no databases, secrets, or live cloud resources exist in this repository.
