# GitHub Actions Policy

## Default position
Do not add automation merely because it is possible. Every workflow needs a defined purpose, owner, trigger, permission set, cost profile, and failure-handling plan.

## Before adding a workflow
Document its purpose, triggers and frequency, required permissions and secrets, expected runtime and cost, overlapping workflows, validation, failure notification, and rollback behavior.

## Security
- Set explicit least-privilege permissions.
- Never expose secrets to untrusted pull-request code.
- Pin third-party actions to full commit SHAs where practical.
- Validate and constrain user-controlled inputs.
- Do not print credentials or sensitive environment values.
- Use concurrency controls when overlapping runs could conflict.

## Efficiency
Avoid unnecessary matrix expansion, repeated builds, and redundant triggers. Use path filters when appropriate. Do not run Android emulators or expensive integration tests for documentation-only changes unless specifically required. Prefer manual or narrowly scoped triggers for maintenance tasks that do not need continuous automation.

## Approval
Creating or enabling workflows in another repository, changing Actions permissions, or introducing paid usage requires explicit approval for that target. Central policy publication does not enable workflows elsewhere.

## Review
Periodically check for obsolete workflows, excessive permissions, unmaintained actions, unexpected usage, and unnecessary secrets.
