# Synchronization Manifest Schema Validation Report

**Scope:** Read-only validation of the checked-in central synchronization manifest schema and current manifest.  
**Schema version:** 1.0.0  
**Central standards version:** 0.3.0  
**Schema source:** `R32A10/.github` main, commit `e2089a870587df2f145ef43122b09f15cc10168f`; file SHA `0aa1292401eac53b8df3b22a58612103eaf33d71`  
**Validator:** Python `jsonschema` 4.26.0; Draft 2020-12; `FormatChecker` enabled.  
**Execution:** Local/manual validation. No CI workflow was added or run.

## 1. Safety boundary

- No repository was enrolled.
- `SYNC_MANIFEST.json` remains an empty target list.
- No target repository, managed path, secret, token, GitHub App, workflow, or permission was added.
- The schema and manifest were not modified during validation.
- This report records findings only; it does not authorize synchronization.

## 2. Validation procedure

The schema was read back from the central repository and checked with `Draft202012Validator.check_schema`. Schema validation passed. Test instances were then checked using the same Draft 2020-12 validator with date-time format checking enabled.

## 3. Test results

| Test case | Expected | Actual |
|---|---|---|
| Current empty manifest | Accept | Pass |
| Valid draft target with pending approval and one managed path | Accept | Pass |
| Missing required top-level property | Reject | Pass |
| Unsupported schema version | Reject | Pass |
| Unknown top-level property | Reject | Pass |
| Invalid repository identifier format | Reject | Pass |
| Unsafe deletion policy value | Reject | Pass |
| Malformed approval date-time | Reject | Pass |
| Enrolled target with pending approval | Reject | **Gap: accepted** |
| Approved target with null approver, date, and reference | Reject | **Gap: accepted** |
| Source path containing `../` and absolute target path | Reject | **Gap: accepted** |
| Duplicate repository entries in `targets` | Reject | **Gap: accepted** |

The test run confirms that the current empty manifest is valid and that the schema rejects several malformed structures. It also confirms the four acceptance gaps listed above.

## 4. Findings requiring remediation

1. **Approval-state consistency:** `enrollment_state: "enrolled"` is accepted with `approval.status: "pending"`. An `approved` state is also accepted when all approval evidence fields are null. Conditional requirements must tie enrollment state to complete approval evidence.
2. **Path safety:** source and target paths containing traversal segments such as `../`, absolute paths, and ambiguous path forms are not rejected. A portable repository-relative path policy is required.
3. **Duplicate repositories:** the same repository can appear more than once in `targets`. Add deterministic uniqueness validation by repository identifier.
4. **Managed-path collisions:** the schema does not prevent duplicate or overlapping target paths. This must be checked before any changes are proposed.

These are schema/validation gaps. They do not indicate that synchronization has occurred.

## 5. Required next work

- Add conditional approval rules and tests for every enrollment state.
- Define a portable path grammar and reject absolute paths, traversal, empty segments, and ambiguous separators.
- Enforce unique target repositories and unique/non-overlapping managed target paths. Where JSON Schema cannot express the rule reliably, enforce it in the validator implementation.
- Add reusable positive and negative regression fixtures and run them against the checked-in schema.
- Keep the manifest empty until remediation, regression tests, exact pilot scope, and owner approval are complete.

## 6. Acceptance status

**Not accepted / not locked.** The schema passes its Draft 2020-12 meta-schema check and basic tests, but the identified gaps prevent its acceptance as an authorization input for automated synchronization. No synchronization implementation may rely on this manifest until remediation and regression tests pass.
