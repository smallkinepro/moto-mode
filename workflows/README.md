# workflows

Six stages, one owner each, one gate between each. A stage is not finished until its gate passes with evidence.

```mermaid
flowchart LR
  I[Intake<br/>chief of staff] --> S[Spec lock<br/>data architect]
  S -->|spec-lock-pass| B[Build<br/>data or analytics engineer]
  B -->|build-ship| V[Verify<br/>reviewer]
  V -->|review + quality| SH[Ship<br/>data or analytics engineer]
  SH -->|ship-verify| D((Done))
  V -. fail .-> B
  SH -. fail .-> B
  V -. failure or correction .-> R[Retro<br/>data architect]
  SH -. failure or correction .-> R
  R -->|update skill or rule| S
```

| Stage | Doc | Gate | Human approval? |
|---|---|---|---|
| Intake | [intake.md](intake.md) | ticket has grain, scope, and observable checks | Priority and new projects |
| Spec lock | [spec-lock.md](spec-lock.md) | spec-lock-pass | Spec sign-off (grain, metrics, sources, SLAs) |
| Build | [build.md](build.md) | build-ship | No |
| Verify | [verify.md](verify.md) | code-review-checklist + specialty gate | No |
| Ship | [ship.md](ship.md) | ship-verify | Public, paid, scheduled, or irreversible actions |
| Retro | [retro.md](retro.md) | skill or rule updated (`docs/maintaining.md`) | No |
