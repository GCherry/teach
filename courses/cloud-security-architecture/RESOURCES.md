# Zero-Trust Cloud Security Architecture Resources

## Primary System Anchor (`ChiefGyk3D/Clouds-Against-Humanity`)

- [Repository Home](https://github.com/ChiefGyk3D/Clouds-Against-Humanity) — [Reading Order](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Reading-Order.md), [Architecture Overview](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Architecture-Overview.md)
  End-to-end open-source cloud security engineering system spanning layered OpenTofu stacks, OPA policy gates, Threat Dragon models, and local `$0` defensive labs. Use for: anchoring every **Lesson** and **Reference Sheet** in real, tested infrastructure code.

## Phase 1 — Zero-Trust Network & Host Hardening

- [Why ZTNA, Not a VPN](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Why-ZTNA-Not-a-VPN.md) — [Twingate Architecture](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Twingate.md), [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)
  Contrasts outbound-only identity-aware ZTNA Connectors against perimeter VPNs and public SSH bastions, including NIST SP 800-207 mapping and control-plane trade-offs. Use for: **Reference Sheet 0001** and **Lesson 0001**.
- [DigitalOcean Network and Firewalls](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/DigitalOcean-Network-and-Firewalls.md) — [Networking Basics](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Networking-Basics-for-This-Project.md), [Why Not Private Droplets Yet](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Why-Not-Private-Droplets-Yet.md), [AWS: The Same Four Pieces](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Provider-AWS-The-Same-Four-Pieces.md), [`stacks/00-foundation`](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/tree/main/stacks/00-foundation), [`stacks/10-access`](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/tree/main/stacks/10-access)
  Default-deny VPC segmentation, DigitalOcean tag-attached firewalls vs. AWS Security Group references, east-west stateful egress rules, public IP vs. NAT trade-offs, and metadata endpoint limits. Use for: **Reference Sheet 0001** and **Lesson 0002**.
- [Droplet Hardening](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Droplet-Hardening.md) — [`modules/twingate-bootstrap/cloud-init.yaml.tftpl`](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/modules/twingate-bootstrap/cloud-init.yaml.tftpl), [First Hour on a New System](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/First-Hour-on-a-New-System-Updates-and-Baseline.md), [Patch Management and Automatic Security Updates](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Patch-Management-and-Automatic-Security-Updates.md), [Plan for Failure, Blast Radius, and Assuming Breach](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Plan-for-Failure-Blast-Radius-and-Assuming-Breach.md)
  First-boot `cloud-init` hardening, pinned GPG package key verification (`cah-apt-key-check`), opt-in `nftables` host/metadata locks, automatic security patching, and blast-radius containment. Use for: **Reference Sheet 0001** and **Lesson 0003**.

## Phase 2 — Security-as-Code, Secrets & CI Gates

- [OpenTofu Stacks and Architecture](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/OpenTofu-Stacks-and-Modules.md) — [Plans, State, Drift, and Recovery](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Plans-State-Drift-and-Recovery.md)
  Layered stack boundaries (`00-foundation` through `50-edge`), state locking, drift detection, and recovery drills. Use for: **Reference Sheet 0002** and **Lesson 0004**.
- [Spacelift Pipeline](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Spacelift.md) — [`plan.rego`](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/.spacelift/policies/plan.rego), [`push.rego`](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/.spacelift/policies/push.rego)
  Policy-as-code enforcement with OPA/Rego tests (`plan_test.rego`, `push_test.rego`) and no-local-apply controls. Use for: **Lesson 0005**.
- [Doppler and Secrets](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Doppler-and-Secrets.md) — [Secrets From Day One](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Secrets-From-Day-One.md)
  Zero-credential repositories, runtime secret injection, and automated leak detection. Use for: **Lesson 0006**.
- [CI Tests and Cost Gate](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/CI-Tests-and-Cost-Gate.md) — [`scripts/ci_cost_gate.sh`](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/scripts/ci_cost_gate.sh), [Labs: Break It on Purpose](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Labs-Break-It-on-Purpose.md)
  Local `$0` break-it-on-purpose exercises verifying cost ceilings, policy rejections, and CI test gates. Use for: **Lesson 0007**.

## Phase 3 — Threat Modeling & Attack Surface

- [Threat Model Directory](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/threat-model/README.md) — [STRIDE Model](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/threat-model/clouds-against-humanity.threat-dragon.json), [MITRE ATT&CK Model](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/threat-model/clouds-against-humanity.attack.threat-dragon.json), [MITRE ATLAS Model](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/threat-model/clouds-against-humanity.atlas.threat-dragon.json)
  Machine-readable OWASP Threat Dragon models covering trust boundaries `B1–B8` and AI-tooling boundaries `AB1–AB5`. Use for: **Reference Sheet 0003**, **Lesson 0008**, and **Lesson 0009**.
- [Threat Model Guide](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Threat-Model.md) — [Threat Frameworks: STRIDE, ATT&CK, and ATLAS](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Threat-Frameworks-STRIDE-ATTACK-ATLAS.md)
  Applies `Mitigated`, `Open`, and `UNVERIFIED` evidence rigor across defender and attacker perspectives. Use for: **Lesson 0008** and **Lesson 0009**.
- [Attack Surface: List, Shrink, Measure](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Attack-Surface-List-Shrink-Measure.md) — [DMZ Hardening Checklist](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/DMZ-Hardening-Checklist.md)
  Concrete method for inventorying exposed ports, shrinking ingress, and hardening internet-facing DMZ edges. Use for: **Lesson 0010**.

## Phase 4 — Cross-Boundary Telemetry & Defensive Labs

- [Telemetry Crosses the Trust Boundary](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Telemetry-Crosses-the-Trust-Boundary.md)
  Architectural rules for shipping metrics and security events out of cloud enclaves without opening inbound firewall ports. Use for: **Reference Sheet 0004** and **Lesson 0011**.
- [Demo Monitoring Stack Lab](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Lab-Demo-Monitoring-Stack.md) — [`labs/demo-monitoring/docker-compose.yml`](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/labs/demo-monitoring/docker-compose.yml)
  Local Docker Compose Prometheus + Grafana multi-site stack for diagnosing silent-failure blind spots. Use for: **Lesson 0012**.
- [Cross-Tenant DLP Lab](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/labs/cross-tenant-dlp/README.md) — [Email Security Lab](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/labs/email-security/README.md), [Deception & Honeypots: Safety and Law](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/docs/wiki/Deception-and-Honeypots-Safety-and-Law.md)
  Local `$0` defensive labs for tenant data boundaries, SPF/DKIM/DMARC triage, and lawful deception guardrails. Use for: **Lesson 0013** capstone.
