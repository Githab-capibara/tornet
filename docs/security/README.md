# Security

- **Authors:** @Githab-capibara

This directory contains **security-oriented documentation** for TorNet — threat models, disclosure policies, audit procedures, and defensive design decisions.

## Directory map

| File | Purpose |
|------|---------|
| [01-threat-model.md](01-threat-model.md) | Assets, adversaries, and trust boundaries for TorNet |
| [02-responsible-disclosure.md](02-responsible-disclosure.md) | How to report and triage security vulnerabilities |
| [03-audit-procedure.md](03-audit-procedure.md) | Step-by-step security audit checklist for contributors |
| [04-kill-switch-audit.md](04-kill-switch-audit.md) | Deep dive into kill switch attack surface and verification |
| [05-guard.md](05-guard.md) | Automated security guardrails: CI checks, SAST, dependency scanning |

Use [`template.md`](template.md) as the starting point for a new security document.

## Cross-references

- → [Threat model](01-threat-model.md) — assets, adversaries, trust boundaries
- → [Kill switch mechanism](../mechanisms/02-kill-switch.md) — iptables chain implementation
- → [Kill switch ADR](../adr/03-kill-switch-iptables.md) — why the chain is named TORNET-KILLSWITCH
- → [CI gate and quality tiers](../pipeline/02-ci-gate-and-quality-tiers.md) — where automated guards run
- → [Security policy](../governance/03-security-policy.md) — disclosure process for contributors
- → [Documentation root](../README.md)