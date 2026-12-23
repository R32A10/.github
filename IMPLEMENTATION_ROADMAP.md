# Central GitHub Standards Implementation Roadmap

**Current release:** 0.3.0  
**Current state:** central baseline registered; synchronization not implemented.

## Stage 0 — Establish the central repository
- [x] Create public R32A10/.github repository.
- [x] Register initial governance documents.
- [x] Verify the initial documents through GitHub reads.
- [x] Review the initial documents for structural gaps.
- [ ] Complete formal consistency and security review.
- [ ] Lock the initial governance baseline after all review criteria pass.

## Stage 1 — Define platform behavior and synchronization design
- [x] Document the special behavior of the account-level .github repository.
- [x] Distinguish default community health files from general file synchronization.
- [x] Compare synchronization approaches.
- [x] Propose pull-request-based synchronization and explicit enrollment.
- [ ] Review and approve the selected design.
- [ ] Resolve the first pilot and managed-file scope.

## Stage 2 — Define the synchronization manifest
- [x] Draft a strict JSON Schema for explicit target and path allowlisting.
- [x] Create an empty manifest; no target is enrolled.
- [ ] Validate the schema against positive and negative test cases.
- [ ] Define exact path ownership and exclusions for the pilot.
- [ ] Define conflict detection and stop conditions in the implementation.
- [ ] Define version compatibility and migration behavior.
- [ ] Define dry-run output and audit records.

## Stage 3 — Prepare the pilot
- [ ] Select one target repository explicitly.
- [ ] Inspect its current files and workflows.
- [ ] Approve the exact managed paths.
- [ ] Choose manual pilot or GitHub App implementation.
- [ ] Approve permissions and rollback plan.

## Stage 4 — Execute and verify the pilot
- [ ] Run a read-only comparison.
- [ ] Review the generated diff.
- [ ] Apply only through the approved method.
- [ ] Verify no unapproved paths changed.
- [ ] Verify project-specific content was preserved.
- [ ] Record evidence and owner acceptance.

## Stage 5 — Expand by explicit enrollment
- [ ] Review pilot results.
- [ ] Enroll additional repositories one at a time.
- [ ] Never assume all account repositories are targets.
- [ ] Maintain per-repository exclusions and adoption records.

## Stage 6 — Ongoing maintenance
- [ ] Version central standards.
- [ ] Review synchronization failures and conflicts.
- [ ] Periodically review permissions and app installation scope.
- [ ] Remove obsolete managed paths only through explicit approval.
- [ ] Keep project-specific decisions authoritative.

## Global stop conditions
Stop if the target is ambiguous, approval is missing, a managed path contains project-specific content, a conflict is detected, permissions exceed the approved scope, a paid service would be enabled, or rollback cannot be demonstrated.

A stage is not locked merely because its checklist has been drafted. Lock requires completed checks and evidence.
