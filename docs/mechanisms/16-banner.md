# 16. Banner Output

- **Status:** Accepted
- **Date:** 2026-10-18
- **Deciders:** @ByteBreach
- **Related:** [mechanisms/14-startup-checks.md](14-startup-checks.md), [mechanisms/13-json-output.md](13-json-output.md)
- **Authors:** @Githab-capibara

## Context

Interactive runs should show a recognizable ASCII banner so operators can tell at a glance that TorNet started. JSON mode (`--json`) must stay machine-parseable, so the banner has to be suppressible and must never share stdout with structured output.

## Mechanism

`print_banner()` lives in `tornet/banner.py` and prints a fixed f-string with 24-bit ANSI colors (`green`, `red`, `white`, `cyan`, `reset` defined at module top): a boxed `TORNET` wordmark with the `(ByteBreach)` label.

Call site — `main()` in `tornet/tornet.py`, after the gate sequence (config, tor, requests, internet) and immediately before `initialize_environment()`:

```python
if not args.json:
    print_banner()
```

- `--json` → banner skipped entirely; stdout stays clean for the JSON contract.
- No flags/args, no return value, no logging side effects beyond the `print`.

## Implementation details

- Import: `from .banner import print_banner` (top of `tornet.py`).
- Runs after `check_internet_connection()` and before the 5 s settle sleep.
- Colors are raw ANSI escapes; no `--color` toggle and no NO_COLOR handling — output is aimed at interactive terminals.

## Testing

```bash
tornet --interval 60            # banner visible on stdout before rotation logs
tornet --json --interval 60      # no banner; first byte is JSON
```

## Alternatives considered

- **`--banner/--no-banner` flag:** rejected — `--json` already implies no banner; a second flag duplicates state.
- **Lazy import of colors:** rejected — five module-level string constants are cheaper to read than a helper.
