# Development backlog

## Completed — 2026-11-28

Reject nonfinite/nonnumeric/bool/missing sensor values before returning an action status; finite numeric strings remain supported. Optional timestamp metadata must be string/null, without a freshness claim. CLI invalid JSON/read/value failures return exit 2 without measurements or decoder text. Inclusive ranges and valid-input actions remain unchanged. No live actuator control or hardware safety validation.

## Next

1. Review source/schema parity with the separate website teaching replay; do not treat metadata strings as validated timestamps.
2. Keep actual sensor calibration, device timestamps and actuator safeguards separate from these offline rules.

## 2026-12-03

Added separate tested Python synthetic high-temperature replay policy, preserving existing operator rules. Distinct timestamps, inclusive clear boundary, freshness and outage resets explicit; no actuation or measured hardware claim. Next: maintain Python/browser parity before adding scenario complexity.
