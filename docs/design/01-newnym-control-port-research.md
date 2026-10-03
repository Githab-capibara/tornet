# 01. Control Port NEWNYM vs Service Restart — External Docs Research

- **Status:** Research note
- **Date:** 2026-10-03
- **Deciders:** @Githab-capibara
- **Authors:** @Githab-capibara
- **Researcher:** @Githab-capibara
- **Purpose:** Evaluate how TorNet should force a fresh exit IP — control-port `NEWNYM` or full service restart — before the choice was locked in as architecture.
- **Feeds into:** [adr/02-newnym-via-control-port.md](../adr/02-newnym-via-control-port.md), [mechanisms/01-ip-rotation.md](../mechanisms/01-ip-rotation.md)

## Context

TorNet's core loop rotates the exit IP repeatedly (`--interval`, `--count 0`
for infinite runs). Two Tor-side mechanisms produce a new circuit: send the
`NEWNYM` signal over the Tor control port, or restart the whole `tor`
process. The choice multiplies per rotation — downtime, privileges required,
and failure modes all scale with how often the tool rotates. This note
records the research behind [ADR-02](../adr/02-newnym-via-control-port.md).

## Research

- **Tor control protocol (`NEWNYM`)** — the control port accepts a
  signal that asks Tor to rebuild circuits; existing connections close
  gracefully and bootstrap is not re-run. Source: Tor control-spec,
  `https://spec.torproject.org/tor-spec/`.
- **Tor manual (`SIGNAL NEWNYM`)** — documented as "reload the node's
  configuration and rebuild the router" without process restart.
  Source: `https://manpages.debian.org/unstable/tor/tor.1.en.html`.
- **Stem controller library** — `stem.control.Controller.signal(Signal.NEWNYM)`
  implements the handshake, including cookie authentication against
  `/run/tor/control.authcookie`; on Debian the `debian-tor` group can read
  the cookie, so no `sudo` is needed for group members.
  Source: `https://stem.torproject.org/control.html`.
- **Service restart path** — `systemctl restart tor` / `service tor restart`
  tears down all circuits, re-runs bootstrap (seconds of downtime), and
  requires elevated privileges on every rotation.

## Findings

- **Finding 1:** `NEWNYM` yields a new exit circuit without bootstrap delay —
  sub-second rotations vs multi-second restarts, which compounds under
  `--count 0`.
- **Finding 2:** control-port auth via the Debian auth cookie works for
  unprivileged `debian-tor` group members; restart always needs
  service-manager privileges.
- **Finding 3:** restart remains a valid fallback on locked-down systems
  where the control port is unreachable or the cookie is unreadable —
  keeping both paths covers every privilege model.

## Recommendations

- **Adopt as designed:** primary path = control-port `NEWNYM` via `stem`,
  fallback = service reload on control-port failure; never escalate to
  `sudo` for routine rotations.
- **Rejected / deferred:** restart-only rotation — rejected because
  per-rotation downtime and privilege escalation compound in infinite
  rotation loops; revisit only if a target platform lacks any control-port
  access (then the existing fallback already covers it).

## References

- Tor control-spec — `NEWNYM` signal semantics (`https://spec.torproject.org/tor-spec/`)
- Debian `tor(1)` man page — `SIGNAL NEWNYM` behavior (`https://manpages.debian.org/unstable/tor/tor.1.en.html`)
- Stem control docs — cookie auth + `Controller.signal()` (`https://stem.torproject.org/control.html`)
- [ADR-02](../adr/02-newnym-via-control-port.md) — the decision this research fed
- [IP rotation mechanism](../mechanisms/01-ip-rotation.md) — how the chosen path is implemented
