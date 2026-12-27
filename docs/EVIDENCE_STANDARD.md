# Evidence and confidence standard

## Claim labels

| Label | Meaning |
|---|---|
| Observed | Directly extracted or measured |
| Derived | Reproducible calculation from observations |
| Inferred | Strongly supported, not directly observed |
| Hypothesis | Plausible and testable, not established |
| Unknown | Evidence is insufficient |

## Finding template

```yaml
id: GC-YYYYMMDD-###
title:
status: observed | derived | inferred | hypothesis | unknown
app:
  package: com.raongames.growcastle
  version_name:
  version_code:
  artifact_sha256:
environment:
  android_api:
  abi:
  emulator_or_device:
  tool_versions:
method:
date_utc:
preconditions:
observation:
derivation:
confidence: high | medium | low
evidence:
  - path_or_id:
limitations:
next_test:
```

## Experiment record
For runtime work record the exact starting state and whether it is disposable, the one variable changed, exact action, timestamps/environment, before/after result, raw evidence path/hash, repeat count and inconsistencies.

## Reproducibility rules
- Hash original artifacts with SHA-256; never overwrite them.
- Keep raw evidence local and immutable; cite path/hash/ID in reports.
- Distinguish tool output from its interpretation.
- Record negative results and their test conditions.
- A UI value is not automatically a formula or authoritative server value.
- Recheck version-sensitive findings whenever the app changes.
- Never include credentials, player identifiers, private addresses or another user's data.
