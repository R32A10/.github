# Draft 1.1.0 Validation Results

**Status:** Exact-branch local validation completed successfully for the current 19-test suite. Owner review and acceptance are still required.  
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

## Latest revision — exact-branch validation completed

The exact current branch files were fetched from GitHub and copied byte-for-byte into an isolated local test directory. Their Git blob hashes were recomputed locally and matched the GitHub blob SHAs:

- `schema.json`: `3afe64bdd4da7d8f6a70a01fc090b474530b746c`
- `validate_manifest.py`: `7ce08f330ffb3e0bb39e0bdaf21a6617680003c9`
- `test_validate_manifest.py`: `2342f2535a4f71911ba63cda5af5548df9bd3f75`

Executed against those hash-matched files:

- `python -m unittest -v`: **19 tests passed; 0 failures**.
- `Draft202012Validator.check_schema`: PASS.
- Empty 1.1.0 manifest validated with `FormatChecker`: PASS.
- CLI smoke test `python validate_manifest.py schema.json empty-manifest.json`: PASS.
- No GitHub Actions workflow was added or run.

These results apply to the exact file revisions identified by the blob SHAs above. The test run does not validate GitHub API integration, repository write behavior, symlink resolution, or a live synchronization operation.

## Earlier revisions — historical evidence

The candidate was subsequently extended to:

- Reject malformed owner/repository identifiers containing `.` or `..` path segments and trailing-dot segments.
- Reject unsafe exclusion patterns, including traversal.
- Require exact literal `source_path` and `target_path` values; wildcard metacharacters `*`, `?`, `[` and `]` are rejected both by the JSON Schema pattern and companion validator.
- Preserve glob syntax for exclusion patterns, subject to the validator's path-safety checks.
- Add four regression test methods across the successive revisions for repository identifiers, exclusion patterns, literal managed paths, and accepted safe exclusion globs.

The earlier 15-test run applies only to its earlier revision and is retained as historical evidence, not as the current result.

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
