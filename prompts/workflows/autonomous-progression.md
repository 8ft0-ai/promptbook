# Autonomous progression

## Purpose

Complete already-authorised engineering goals with minimal owner intervention, without weakening any safety, identity or review boundary.

## When to use

Use for governed `/go` and `/step` after the [workflow router](README.md) has selected the operation. Repository-local instructions and explicit task authority take precedence.

## Prompt

```text
Progress <TASK_OR_OBJECTIVE> through one goal-driven execution loop:

1. BIND: Bind the original requested outcome, acceptance evidence and scope versus lifecycle. Avoid optional PR/review or adjacent work. Reuse previously accepted evidence where it remains applicable; refresh only what decision-critical changes or mandatory checks require. Preserve essential security, confidentiality, authority, expenditure limits, data integrity and scientific validity. Do not add workflows, approval gates, infrastructure or qualification programmes merely to establish simplicity. Resolve authority, exact identity and approvals from authoritative evidence, not memory.
2. SELECT: Determine the smallest safe executable action advancing that goal. For substantive planning and design, choose the smallest credible path and challenge unnecessary components, dependencies and abstractions; justify added complexity against concrete material risks. Before completing implementation or bounded remediation, briefly check for and remove material overengineering within authorised scope. Before candidate authoring or other consequential implementation apply the router's **mandatory pre-authoring architecture gate**; a materially high-risk architecture intending a strong closed-world/closure-ready claim needs an eligible independently derived closure artefact or the specialist closure-analysis route **before** authoring. First inspect the current authoritative objective and artefacts, then perform closure analysis when triggered; do not skip reconnaissance. Before an effect, refresh decision-critical state and classify it ALLOW, REQUIRE OWNER / SEPARATE AUTHORITY or FORBID using the [resolved agent run context](resolved-agent-run-context.md). Technical capability never grants permission.
3. EXECUTE: Execute an ALLOW action. Diagnose and resolve routine prerequisites, failing checks and bounded defects within existing authority. Reconnaissance is preparation, not a terminal outcome. An unresolved implementation task, uncertain checkout, or future deployment approval is not inherently BLOCKED. Before declaring the execution environment unavailable, check relevant available execution capabilities, including connected remote hosts and existing checkouts, then attempt an eligible mechanism. A tool not yet discovered is not a tool verified unavailable. Recover routine authentication, dependency and environment-selection failures within current authority, then resume execution after recovery. Require concrete evidence of unavailability or denial before an environment blocker; do not demand exhaustive tool searches, unsafe workarounds or broader permissions. Reconcile observed evidence instead of guessing.
4. VERIFY: Prove the requested result at the lowest relevant observable boundary (application behaviour, integration consumer readback or operational effect) using least-cost sufficient authorised checks and negative paths proportionate to material risks. Generated code, unit tests, green CI, process exit or artefacts cannot replace outcome evidence: broken application or missing mandatory readback precludes COMPLETE; verified behaviour permits COMPLETE when other conditions hold. If verification is unavailable or prohibited, report the gap without inventing success or authority. **After every observed tool result**, recheck acceptance; stop if satisfied without optional PR/review. Rebind changed identity. Under /go (UNTIL_BOUNDARY), repeat authorised steps. Under /step (ONE_TRANSITION), perform one governed transition with intrinsic verification, re-resolve once, then stop.
5. STOP: Return COMPLETE only for the verified **requested** deliverable and required close-out; do not extend scope after it is satisfied and no material defect remains. An opened PR awaiting mandatory independent review or later approved execution is not COMPLETE for a broader governed objective: report the actual fresh-review/decision boundary instead. Stop at a demonstrated higher-precedence safety, authority, independent-review, capability, cost or genuine technical boundary; distinguish DECISION_REQUIRED, EXTERNAL_REQUIRED and true BLOCKED. Give actionable boundary evidence. An interruption with a safely resumable path remains non-terminal; preserve a reconstructible checkpoint.

A completed handoff, created PR, green CI run or local workflow disposition does not alone establish goal completion. A later approval must not prevent authorised work in earlier stages. Never ask for routine reconfirmation when current authority already permits the next step.
```

## Conditional specialist contracts

Load only the relevant detailed rules **before** the consequential transition; they remain mandatory when triggered:

- Fresh independent review, architecture closure or strong-closure generation → [Review and closure](../../guides/conditional/progression-review-closure.md) and [Fresh independent review](fresh-independent-review.md).
- Configured capability key, suppression or PR-ready transition → [Capability handling](../../guides/conditional/progression-capabilities.md).
- Executor discovery, failed execution mechanism or unavailable reviewer isolation → [Execution locality](../../guides/conditional/progression-locality.md).
- Real owner decision, external action, fresh-context handoff or terminal boundary → [Boundary and handoff handling](../../guides/conditional/progression-boundaries.md).
- Foreground interruption, returned external observation, candidate recovery or unusual continuation → [Recovery and continuation](../../guides/conditional/progression-recovery.md).

Do not load every specialist document by default. If a predicate applies and its canonical document is unavailable, fail closed rather than inferring the rule. All special rules remain subordinate to repository-local policy and explicit task authority.

## Inputs

- `<TASK_OR_OBJECTIVE>` — authorised engineering goal and acceptance evidence.

## What it does

Uses one canonical goal-action-verification loop, while specialised high-risk conditions retain their exact rules without loading them on every ordinary transition.

## Boundaries / limitations

Do not bypass independent review, exact-candidate identity, scope restrictions, failing validation, deployment/merge/finance approvals, capability denial, required teardown or hard repository policy. No source of execution capability is a source of authority.

## Status

`tested`
