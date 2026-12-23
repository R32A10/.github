# Change Control

## Change classes
- **Read-only inspection:** collect and report; no repository state changes.
- **Draft:** prepare proposed content; no commit or push.
- **Register:** write approved content to the designated repository and record the commit.
- **Lock:** declare final only after every acceptance criterion and required evidence is complete.
- **Synchronization:** apply an approved central standard to a named target under an approved plan.

## Required change record
For material changes identify:
1. Target repository and exact paths or settings.
2. Reason and expected result.
3. Whether the change is central, shared, or project-specific.
4. Potential conflicts and affected workflows.
5. Validation and rollback approach.
6. Required approval and evidence of success.

## Approval boundaries
- Approval for the central .github repository applies only to that repository unless additional targets are explicitly named.
- Approval to inspect does not authorize editing.
- Approval to register central documents does not authorize synchronization to project repositories.
- Changes to secrets, permissions, visibility, default branches, branch protection, billing, or production data require specific explicit approval.
- Never infer approval from an unrelated previous task.

## Safe execution
Inspect the current state; confirm target and scope; check conflicts; make the smallest safe change; capture commit or setting state; validate; report paths, commit identifiers, checks, and unresolved items.

## Rollback
Define a recovery path before risky changes. Prefer revert commits or restoring previous values. Do not rewrite shared history or force-push without explicit approval.

## Completion
A successful write is not proof of correctness. A change is complete only after required validation passes. A scope is locked only after all required items and evidence are reviewed and accepted.
