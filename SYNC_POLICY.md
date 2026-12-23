# Central Standards Synchronization Policy

**Status:** Design baseline only. No target repository is enrolled or synchronized by this publication.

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

## Synchronization design
Possible approaches include documentation links, manual copy, pull-request updates, or controlled automation. No approach is selected here. Compare security, permissions, maintenance, auditability, and cost before selection.

## Versioning
Every published standards set must have a version. Targets should record the adopted version. Updates must be reviewable and must not silently apply breaking changes.

## Current state
This policy does not create an app, install an application, add secrets, create workflows, or modify any target repository. All seven existing R32A10 repositories remain untouched by this initial setup.
