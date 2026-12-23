# Draft 1.1.0 Validation Results

**Status:** Candidate validation evidence is partial; the latest validator/test changes still require execution. Owner review and acceptance are also required.  
**Schema dialect:** JSON Schema Draft 2020-12  
**Validator dependency previously used:** Python `jsonschema` 4.26.0 with `FormatChecker` enabled  
**Execution:** Local/manual; no GitHub Actions workflow was added or run.

## Previously executed checks

At the earlier candidate revision, before the latest repository-identifier and exclusion-pattern checks were added:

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
- Earlier regression run: **15 tests passed; 0 failures.**

## Latest changes — execution pending

The validator and test suite were subsequently extended to:

- Reject malformed owner/repository identifiers containing `.` or `..` path segments and trailing-dot segments.
- Reject unsafe exclusion patterns, including traversal.
- Add two regression test methods for these cases.

The current suite contains 17 test methods. **The latest 17-test suite and updated validator have not yet been executed in the available environment. Do not treat the earlier 15-test result as verification of this latest revision.** Re-run:

```sh
python -m unittest -v
python validate_manifest.py schema.json /path/to/manifest.json
```

CLI smoke test at the earlier revision confirmed that an empty 1.1.0 manifest is accepted (exit 0) and the active 1.0.0 manifest is rejected by the 1.1.0 draft schema (exit 1), as intended.

## Remaining limits

- These checks do not authorize any repository or path.
- The active root schema remains version 1.0.0; this draft does not replace it.
- The active root manifest remains empty.
- Before a real file-application system exists, it must resolve paths against the target repository root, reject symlink escapes, re-read target state, stop on conflicts, and produce a reviewable diff before writing.
- No sync execution, enrollment, CI workflow, token, GitHub App, or permission change was performed.

**Acceptance:** Not accepted or locked. The latest candidate must pass its regression tests and receive separate owner review before any migration or replacement of the active schema.
