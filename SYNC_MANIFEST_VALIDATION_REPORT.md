# Synchronization Manifest Schema Validation Report

**Scope:** Read-only validation of the central synchronization manifest schema and the current empty manifest.  
**Schema version:** 1.0.0  
**Central standards version:** 0.3.0  
**Source snapshot:** `R32A10/.github` main, commit `e2089a870587df2f145ef43122b09f15cc10168f`  
**Validator:** Python `jsonschema` 4.26.0, Draft 2020-12 validator with date-time format checking  
**Execution type:** Local/manual test; no CI workflow was added or run.

## 1. Safety boundary

- No repository was enrolled.
- `SYNC_MANIFEST.json` remains an empty target list.
- No target repository, managed path, secret, token, GitHub App, workflow, or permission was added.
- The schema and manifest were not modified during this validation.
- This report records findings only; it does not authorize synchronization.

## 2. Validation results

| Test case | Expected result | Observed result |
|---|---|---|
| Current empty manifest | Accept | Pass |
| Valid draft target with pending approval and one managed path | Accept | Pass |
| Missing required top-level property | Reject | Pass |
| Unsupported schema version | Reject | Pass |
| Unknown top-level property | Reject | Pass |
| Invalid repository identifier format | Reject | Pass |
| Deletion policy set to an unsafe value | Reject | Pass |

The tests confirm basic structural validation and several important rejection rules. The current empty manifest is accepted.

## 3. Gaps discovered

The following cases were accepted by the current schema, although they should be blocked before any synchronization implementation relies on the manifest:

1. **Approval-state mismatch:** an entry with `enrollment_state: "enrolled"` and `approval.status: "pending"` is accepted. The schema does not currently enforce consistency between enrollment state and approval evidence.
2. **Unsafe path segments:** source and target paths containing traversal segments such as `../` are accepted. Absolute paths and platform-specific path forms are not explicitly rejected either.
3. **Duplicate repository entries:** the same repository can appear more than once in `targets`. JSON Schema's current structure does not enforce uniqueness by the `repository` property.

These are validation gaps, not evidence that synchronization has occurred. Runtime checks would also be required for path normalization, duplicate/overlapping managed paths, and repository-level uniqueness.

## 4. Required remediation before schema acceptance

- Add conditional validation so an approved/enrolled target cannot have pending or incomplete approval evidence.
- Define and enforce a portable repository-relative path policy; reject absolute paths, traversal segments, empty segments, and ambiguous separators.
- Add a deterministic uniqueness check for target repositories and managed target paths. If this cannot be expressed safely in the selected JSON Schema dialect, enforce it in the manifest-validation implementation and its tests.
- Add positive and negative regression fixtures and run them against the exact checked-in schema file, not a manually reconstructed test object.
- Keep the manifest empty until these checks pass and the pilot scope is separately approved.

## 5. Acceptance status

**Not accepted / not locked.** Basic validation passed, but the discovered gaps prevent approval of the schema for use by an automated synchronization process. No synchronization implementation should consume this manifest as an authorization source until remediation and regression tests are complete.
