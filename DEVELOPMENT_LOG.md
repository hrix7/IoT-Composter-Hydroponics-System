# Development log

## 2026-11-28 — Fail closed on invalid measurements

Reject nonfinite/nonnumeric/bool/missing sensor values before returning an action status; finite numeric strings remain supported. Optional timestamp metadata must be string/null, without a freshness claim. CLI invalid JSON/read/value failures return exit 2 without measurements or decoder text. Inclusive ranges and valid-input actions remain unchanged. No live actuator control or hardware safety validation.

Full 8-test suite and illustrative CLI checked before publication. Workflow policy checks cover pins/read-only credentials; actionlint unavailable. Hosted validation followed after publishing.

## 2026-12-03

Added separate tested Python synthetic high-temperature replay policy, preserving existing operator rules. Distinct timestamps, inclusive clear boundary, freshness and outage resets explicit; no actuation or measured hardware claim. Next: maintain Python/browser parity before adding scenario complexity.

Validation: 12 full-suite tests passed before publication. Original illustrative operator-record evaluation passed; 48 independently executed Python/browser replay rows matched for confirmation counts 1/2/3. Scoped diff/whitespace checks and existing workflow policy tests passed. Workflows, action pins and permissions unchanged. No patient data, paid resources, tuning on holdout data or clinical validation claim.
