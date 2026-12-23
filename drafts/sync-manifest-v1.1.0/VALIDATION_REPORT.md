# Draft 1.1.0 Validation Results

**Status:** Candidate validation evidence is partial; the latest 19-test suite and updated validator still require execution against the exact branch files. Owner review and acceptance are also required.  
**Schema dialect:** JSON Schema Draft 2020-12  
**Validator dependency previously used:** Python `jsonschema` 4.26.0 with `FormatChecker` enabled  
**Execution:** Local/manual; no GitHub Actions workflow was added or run.

## Previously executed checks

At an earlier candidate revision, before the latest repository-identifier, exclusion-pattern, and managed-path wildcard checks:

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
- Earlier regression run: **15 tests passed; 0 failures.** This result applies only to that earlier revision.

## Latest changes — execution pending

The candidate was subsequently extended to:

- Reject malformed owner/repository identifiers containing `.` or `..` path segments and trailing-dot segments.
- Reject unsafe exclusion patterns, including traversal.
- Require exact literal `source_path` and `target_path` values; wildcard metacharacters `*`, `?`, `[` and `]` are rejected both by the JSON Schema pattern and companion validator.
- Preserve glob syntax for exclusion patterns, subject to the validator's path-safety checks.
- Add four regression test methods across the successive revisions for repository identifiers, exclusion patterns, literal managed paths, and accepted safe exclusion globs.

The current suite contains **19 test methods**. **The latest 19-test suite and updated validator have not been executed against the exact current branch files.** A prior attempt using manually reconstructed copies is not accepted as exact-branch test evidence because the reconstructed file blob SHAs did not match GitHub's branch blobs. Do not treat the earlier 15-test result as verification of this latest revision.

Re-run from this directory:

```sh
python -m unittest -v
python validate_manifest.py schema.json /path/to/manifest.json
```

## Remaining limits

- These checks do not authorize any repository or path.
- The active root schema remains version 1.0.0; this draft does not replace it.
- The active root manifest remains empty.
- Before a real file-application system exists, it must resolve paths against the target repository root, reject symlink escapes, re-read target state, stop on conflicts, and produce a reviewable diff before writing.
- No sync execution, enrollment, CI workflow, token, GitHub App, or permission change was performed.

**Acceptance:** Not accepted or locked. The latest candidate must pass its exact-branch regression tests and receive separate owner review before any migration or replacement of the active schema.
