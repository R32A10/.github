# Draft 1.1.0 Validation Results

**Status:** Draft validation passed; owner review and acceptance are still required.  
**Schema dialect:** JSON Schema Draft 2020-12  
**Validator:** Python `jsonschema` 4.26.0 with `FormatChecker` enabled  
**Execution:** Local/manual; no GitHub Actions workflow was added or run.

## Checks completed

- Candidate schema meta-validation: PASS.
- Empty manifest acceptance: PASS.
- Valid draft and approved target acceptance: PASS.
- Pending approval for enrolled target: rejected.
- Incomplete approval evidence for approved target: rejected.
- Path traversal, absolute paths, Windows drive paths, backslashes, repeated separators, and dot segments: rejected.
- Unsafe path segments ending in dots/spaces: rejected, including when not the final segment.
- Windows reserved device names and `.git` metadata paths: rejected.
- Duplicate repository names, including case-only differences: rejected.
- Duplicate and overlapping managed target paths within one repository: rejected.
- Identical path names in separate repositories: accepted.
- Malformed approval date-time: rejected.

## Regression test result

`python -m unittest -v`

**15 tests passed; 0 failures.**

CLI smoke test previously confirmed that an empty 1.1.0 manifest is accepted (exit 0) and the active 1.0.0 manifest is rejected by the 1.1.0 draft schema (exit 1), as intended. The expanded path-segment checks add four regression test methods.

The validator performs repository uniqueness, path collision, and portable path-segment checks in addition to JSON Schema validation.

## Remaining limits

- These checks do not authorize any repository or path.
- The active root schema remains version 1.0.0; this draft does not replace it.
- The active root manifest remains empty.
- Before a real file-application system exists, it must resolve paths against the target repository root, reject symlink escapes, re-read target state, stop on conflicts, and produce a reviewable diff before writing.
- No sync execution, enrollment, CI workflow, token, GitHub App, or permission change was performed.

**Acceptance:** Not yet accepted or locked. The draft must be reviewed before any migration or replacement of the active schema.
