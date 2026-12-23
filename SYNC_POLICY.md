# Central Standards Synchronization Policy

**Status:** Design baseline only. No target repository is enrolled or synchronized by this publication. No synchronization method has been formally selected or approved for implementation.

## Objective
Distribute approved reusable standards while preserving each project's autonomy.

## Non-destructive default
Synchronization must never overwrite project-specific files or decisions, delete files merely because they are absent centrally, alter roadmaps/source code/release settings/secrets/infrastructure, change repository permissions or visibility, or run against every repository by default.

## Explicit enrollment
A target may be enrolled only after:
1. The repository is named explicitly.
2. Owner-approved participation is recorded.
3. Exact centrally managed paths are listed.
4. Existing files and conflicts are inspected.
5. A dry-run or preview is reviewed.
6. Method, permissions, and rollback plan are approved.

## Managed-path manifest
Any future synchronization system must record the target repository, source standard and version, exact managed paths, mode (reference/copy/generated), conflict behavior, exclusions, last applied version and commit, and enrollment approval.

No wildcard ownership of a project's repository is permitted.

## Conflict handling
Never overwrite a diverged target file without review. Preserve local changes. Report both source and target context. Require explicit resolution before applying conflicts. Deletion is a separate, explicitly approved operation.

## Synchronization method status
**No execution method is selected or approved at this time.** The options and recommendations in `SYNC_DESIGN.md` are design guidance only, not implementation authorization.

For clarity:
- **Manual controlled copying** is the proposed low-cost, low-complexity approach for an initial limited pilot, provided each exact file and destination is reviewed and approved first.
- **A GitHub App that proposes pull requests** is the preferred long-term candidate in the design proposal, subject to separate review of permissions, security, operating cost, maintenance, and rollback, followed by explicit owner approval.
- **GitHub account-level default community health files** remain intentionally unused until their account-wide effects and supported file types have been reviewed and explicitly approved.
- A template repository may help with future repository creation but does not synchronize existing repositories.
- A personal access token in a central workflow is not recommended.

These are recommendations for evaluation, not a selected or authorized implementation. The final method decision must be recorded separately after comparing security, permissions, maintenance, auditability, cost, and rollback.

## Versioning
Every published standards set must have a version. Targets should record the adopted version. Updates must be reviewable and must not silently apply breaking changes.

## Current state
This policy does not create an app, install an application, add secrets, create workflows, or modify any target repository. No repository is enrolled and no synchronization has been run. All seven existing R32A10 repositories remain outside central synchronization unless individually reviewed and explicitly approved.
