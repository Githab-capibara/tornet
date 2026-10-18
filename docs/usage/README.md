# Usage

- **Authors:** @Githab-capibara

Operator-facing guides for running TorNet. These documents answer "how do I use
this tool" — from first install to troubleshooting.

## Directory map

| File | Purpose |
|------|---------|
| [01-getting-started.md](01-getting-started.md) | Install and run your first IP change in ~5 minutes |
| [02-command-reference.md](02-command-reference.md) | Every CLI flag, grouped basic vs advanced |
| [03-country-selection.md](03-country-selection.md) | Exit-country codes and how pinning works |
| [04-configuration.md](04-configuration.md) | YAML/JSON config file format and sections |
| [05-troubleshooting.md](05-troubleshooting.md) | Common errors and recovery steps |

Use [`template.md`](template.md) as the starting point for a new usage guide.

## Cross-references

- → [Getting started](01-getting-started.md) — first engagement in ~5 minutes
- → [IP rotation mechanism](../mechanisms/01-ip-rotation.md) — how `--change` works under the hood
- → [Country exit nodes](../mechanisms/06-country-exitnodes.md) — what `--country` writes to torrc
- → [System overview](../architecture/01-system-overview.md) — components and data flow
- → [Documentation root](../README.md)
