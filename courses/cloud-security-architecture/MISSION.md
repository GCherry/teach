# Mission: Zero-Trust Cloud Security Architecture

## Why
Modern cloud systems fail when security is bolted on after deployment through open bastion ports, static credentials, and unverified manual changes. Mastering **Zero-Trust Cloud Security Architecture & DevSecOps** through a real, tested open-source system ([ChiefGyk3D/Clouds-Against-Humanity](https://github.com/ChiefGyk3D/Clouds-Against-Humanity)) gives you concrete architectural judgment—from default-deny networking and policy-gated OpenTofu pipelines to STRIDE/ATT&CK/ATLAS threat modeling and cross-boundary telemetry—without spending a dollar on live cloud infrastructure.

## Success looks like
- Architect default-deny cloud networks using identity-aware ZTNA (Twingate Connectors), tag-attached cloud firewalls, and first-boot `cloud-init` host hardening with bounded blast radius.
- Design layered OpenTofu stacks (`00-foundation` through `50-edge`) governed by Spacelift, OPA/Rego plan and push policies, Doppler zero-credential workflows, and automated CI cost gates—enforcing no-local-apply discipline.
- Produce and audit real threat models across trust boundaries (`B1–B8`) using STRIDE, MITRE ATT&CK, and MITRE ATLAS (`AB1–AB5`), enforcing `Mitigated` / `Open` / `UNVERIFIED` evidence rigor and `list -> shrink -> measure` attack-surface reduction.
- Ship defensive telemetry across trust boundaries with zero inbound listeners, detect silent monitoring failures in multi-site Prometheus/Grafana labs, and apply cross-tenant DLP, email authentication triage, and lawful deception guardrails.

## Constraints
- **Intermediate software-engineer pace:** Skip beginner Git, terminal, JSON/YAML, and basic HTTP/API primers so every **Lesson** stays inside your **Zone of Proximal Development**.
- **`$0` local-first execution:** Every required lab runs locally at zero cloud spend (mocked `tofu test` suites, local OPA policy checks, CI cost-gate scripts, Threat Dragon JSON models, and local Docker Compose monitoring/DLP/email-auth stacks). Live DigitalOcean, Twingate, Spacelift, and Doppler provisioning stays strictly optional in the Phase 4 capstone.
- **Evidence-backed retrieval:** Ground every **Lesson** and **Reference Sheet** in verified primary-source paths from `ChiefGyk3D/Clouds-Against-Humanity`, paired with active prediction labs, decision routers, quizzes, and **Session Handback** loops.

## Out of scope
- Privacy-network and OPSEC deep dives (Tor, I2P, Whonix/Qubes, hardware security modules, cryptocurrency custody).
- Regulatory legal analysis and international privacy-law comparisons (GDPR, PIPEDA, POPIA, PIPL).
- Deep digital forensics and incident-response tooling (`Autopsy`, `Volatility 3`, `Plaso` timelines).
- Mandatory paid cloud account provisioning or live cloud billing.
