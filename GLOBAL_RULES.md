# Global Repository Rules

**Status:** Initial registered baseline. Adoption by other repositories is not implied.

## Scope and precedence
These rules define shared governance expectations. They do not supersede law, platform/security requirements, or explicitly approved project-specific rules.

When rules conflict, prioritize: (1) law, platform and security requirements; (2) approved project-specific constraints; (3) central standards explicitly adopted by the project; (4) general recommendations.

A central rule must never silently overwrite a project-specific decision.

## Repository independence
Each project retains authority over its product scope, requirements, roadmap, architecture, technology choices, source code, release/versioning decisions, signing material, secrets, infrastructure, documentation, issues, and decision history.

Shared standards may govern common processes but must not merge projects or transfer project-specific content between repositories.

## Authorization
- Read access does not imply write authorization.
- Permission to modify one repository does not imply permission to modify another.
- Inspection and reporting are read-only unless a write is explicitly requested and authorized.
- Central setup does not authorize edits to existing repositories.
- Do not change visibility, default branch, branch protection, Actions permissions, or security settings without explicit authorization.

## Quality and evidence
- Inspect before modifying.
- Prefer small, reviewable, reversible changes.
- Verify results after each meaningful write.
- Report evidence, not assumptions.
- Never mark a stage, phase, migration, test suite, or policy complete or locked while required checks remain outstanding.
- An unrun test is not a pass.

## Cost and resources
Prefer free, maintainable options where practical. Do not purchase services, upgrade plans, enable billing, or consume paid resources without explicit approval. Avoid unnecessary CI runs, duplicate workflows, emulator sessions, and repeated builds.

## Documentation
Distinguish requirements, recommendations, proposals, and unresolved decisions. Keep documents actionable and scoped. Do not duplicate project-specific documentation centrally without an approved reason.

## Exceptions
Record the affected project, rule, reason, scope, approver, and review condition. Silence is not an exception.
