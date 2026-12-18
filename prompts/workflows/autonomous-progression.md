# Autonomous progression

## Purpose

Complete authorised goals autonomously without weakening safety, identity or review boundaries.

## When to use

Use for governed `/go` and `/step` after the [workflow router](README.md) has selected the operation. Repository-local instructions and explicit task authority take precedence.

## Prompt

```text
Progress <TASK_OR_OBJECTIVE> through one goal-driven execution loop:

1. BIND: Bind the original requested outcome, acceptance evidence and scope versus lifecycle. Avoid optional PR/review or adjacent work; reuse applicable accepted evidence and relevant curated procedures. Resolve authority, exact identity and approvals from authoritative evidence, not memory.
2. SELECT: Determine the smallest safe executable action advancing that goal. Prefer one competent agent and, where selectable, the lowest sufficient qualified model, reasoning effort and harness; escalate for complexity, risk or inadequate progress. Challenge unnecessary complexity; check simplicity before completing implementation or bounded remediation. Inspect the authoritative objective and artefacts. Before candidate authoring or consequential implementation apply the router's **mandatory pre-authoring architecture gate**, including required closure analysis and fresh review. Before an effect, refresh decision-critical state and classify it ALLOW, REQUIRE OWNER / SEPARATE AUTHORITY or FORBID using the [resolved agent run context](resolved-agent-run-context.md). Technical capability never grants permission.
3. EXECUTE: Execute an ALLOW action. Diagnose and resolve routine prerequisites, failing checks and bounded defects within existing authority. Reconnaissance is preparation, not a terminal outcome. An unresolved task, uncertain checkout or later approval is not inherently BLOCKED. Before declaring an environment unavailable, check relevant available execution capabilities, including connected remote hosts and existing checkouts, then attempt an eligible mechanism. A tool not yet discovered is not a tool verified unavailable. Recover routine authentication, dependency and environment-selection failures within current authority, then resume execution after recovery. Require concrete evidence of unavailability or denial before an environment blocker; do not demand exhaustive tool searches, unsafe workarounds or broader permissions. Reconcile evidence; do not guess.
4. VERIFY: Prove the requested result at the lowest relevant observable boundary (application behaviour, integration consumer readback or operational effect) using least-cost sufficient authorised checks and negative paths. Run existing deterministic checks for machine-checkable criteria before discretionary AI review; preserve required independent review. Generated code, unit tests, green CI, process exit or artefacts cannot replace outcome evidence: broken application or missing mandatory readback precludes COMPLETE; verified behaviour permits COMPLETE when other conditions hold. If verification is unavailable or prohibited, report the gap without inventing success or authority. **After every observed tool result**, recheck acceptance; stop if satisfied without optional PR/review. Rebind changed identity. Under /go (UNTIL_BOUNDARY), repeat authorised steps. Under /step (ONE_TRANSITION), perform one governed transition with intrinsic verification, re-resolve once, then stop.
5. STOP: Return COMPLETE only for the verified **requested** deliverable and required close-out; do not extend scope after it is satisfied. An opened PR awaiting mandatory independent review or later approved execution is not COMPLETE for a broader governed objective: report the actual fresh-review/decision boundary instead. Stop at a demonstrated higher-precedence safety, authority, independent-review, capability, cost or genuine technical boundary; distinguish DECISION_REQUIRED, EXTERNAL_REQUIRED and true BLOCKED. Give actionable boundary evidence. An interruption with a safely resumable path remains non-terminal; preserve a reconstructible checkpoint.

A completed handoff, created PR, green CI run or local workflow disposition does not alone establish goal completion. A later approval must not prevent authorised work in earlier stages. Never ask for routine reconfirmation when current authority already permits the next step.
```

## Conditional specialist contracts

Load applicable mandatory specialist rules **before** the consequential transition:

- Fresh independent review, architecture closure or strong-closure generation → [Review and closure](../../guides/conditional/progression-review-closure.md) and [Fresh independent review](fresh-independent-review.md).
- Configured capability key, suppression or PR-ready transition → [Capability handling](../../guides/conditional/progression-capabilities.md).
- Executor discovery, failed execution mechanism or unavailable reviewer isolation → [Execution locality](../../guides/conditional/progression-locality.md).
- Real owner decision, external action, fresh-context handoff or terminal boundary → [Boundary and handoff handling](../../guides/conditional/progression-boundaries.md).
- Foreground interruption, returned external observation, candidate recovery or unusual continuation → [Recovery and continuation](../../guides/conditional/progression-recovery.md).

Do not load every specialist document by default. If a predicate applies and its canonical document is unavailable, fail closed rather than inferring the rule. All special rules remain subordinate to repository-local policy and explicit task authority.

## Inputs

- `<TASK_OR_OBJECTIVE>` — authorised engineering goal and acceptance evidence.

## What it does

Runs one goal loop with specialist rules only when triggered.

## Boundaries / limitations

Do not bypass independent review, exact-candidate identity, scope restrictions, failing validation, deployment/merge/finance approvals, capability denial, required teardown or hard repository policy. No source of execution capability is a source of authority.

## Status

`tested`
