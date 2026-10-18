# TorNet Documentation

- **Authors:** @Githab-capibara

Canonical documentation index for **TorNet** — privacy-focused CLI for automated IP rotation via Tor.

## Start here

| Guide | Purpose |
|-------|---------|
| [Getting Started](usage/01-getting-started.md) | First engagement in ~5 minutes |
| [Command Reference](usage/02-command-reference.md) | All CLI flags at a glance |
| [IP Rotation](mechanisms/01-ip-rotation.md) | How TorNet rotates your IP |
| [Architecture Overview](architecture/01-system-overview.md) | System structure and data flow |
| [Contributing](governance/01-contributing.md) | How to contribute |
| [ADR Index](adr/README.md) | Architecture decisions index |

## Directory map

| Directory | Purpose |
|-----------|---------|
| [`adr/`](adr/) | Architecture Decision Records, Michael Nygard format |
| [`architecture/`](architecture/) | System structure, Tor integration, configuration layout |
| [`design/`](design/) | Research notes and pre-decision studies |
| [`governance/`](governance/) | Contributing, code of conduct, security policy, project principles |
| [`mechanisms/`](mechanisms/) | 16 runtime mechanisms deep dives |
| [`pipeline/`](pipeline/) | Engagement workflow, CI gates, agent orchestration |
| [`security/`](security/) | Threat model, disclosure, audit procedure, guardrails |
| [`usage/`](usage/) | Operator guides: install, commands, troubleshooting |

## Key entry points

- **Operators** → [Usage README](usage/README.md) → [Getting Started](usage/01-getting-started.md)
- **Contributors** → [Contributing](governance/01-contributing.md) → [Architecture Overview](architecture/01-system-overview.md)
- **Maintainers** → [ADR Index](adr/README.md) → [Dual Installer ADR](adr/05-dual-installer.md) → [Project Principles](governance/04-project-principles.md)
- **Governance** → [Governance README](governance/README.md) → [Contributing](governance/01-contributing.md)
- **Templates** → [Documentation Templates](template.md) — canonical copy-from templates for every category
- **Security review** → [Security README](security/README.md) → [Threat Model](security/01-threat-model.md) → [Kill Switch](mechanisms/02-kill-switch.md)
- **Contribution process** → [Pipeline README](pipeline/README.md) → [Engagement Workflow](pipeline/01-engagement-workflow.md)
- **Architecture** → [Architecture README](architecture/README.md) → [System Overview](architecture/01-system-overview.md)
- **Benchmarks** → [Benchmark Results](architecture/benchmark.svg)
- **Diagrams** → [Architecture Overview](architecture/overview.svg)

## Governance

- [Contributing Guide](governance/01-contributing.md)
- [Code of Conduct](governance/02-code-of-conduct.md)
- [Security Policy](governance/03-security-policy.md)
- [Project Principles](governance/04-project-principles.md)
- [License MIT](../LICENSE)
- **Naming exception:** `AGENTS.md` is intentionally uppercase (service file, same class as `README.md`); every other doc under `docs/` is lowercase + numbered.

## Badges and visual anchors

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![GitHub Stars](https://img.shields.io/github/stars/ByteBreach/tornet?style=social)
![Contributors](https://img.shields.io/github/contributors/ByteBreach/tornet)
![Docs](https://img.shields.io/readthedocs/tornet?label=docs)
![Website](https://img.shields.io/website?url=https%3A%2F%2Fgithub.com%2FByteBreach%2Ftornet)
![Live app](https://img.shields.io/badge/app-TorNet-blue)

<p align="center">
  <img src="architecture/overview.svg" alt="TorNet architecture overview" width="760"/>
</p>

<p align="center">
  <img src="architecture/benchmark.svg" alt="TorNet benchmark donut chart"/>
</p>

## Cross-references

- → [Engagement workflow deep dive](pipeline/04-workflow-deep-dive.md)
- → [Architecture overview](architecture/01-system-overview.md)
- → [Security guard docs](security/05-guard.md)
- → [IP rotation mechanism](mechanisms/01-ip-rotation.md)