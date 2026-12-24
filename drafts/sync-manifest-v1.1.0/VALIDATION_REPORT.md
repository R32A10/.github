# Draft 1.1.0 Validation Results

**Status:** The previous exact-branch 21-test baseline passed. Two regression tests and a last-applied version-ordering check have since been added; the updated 23-test candidate still requires a fresh exact-branch test run. Owner review and acceptance are still required.  
**Schema dialect:** JSON Schema Draft 2020-12  
**Validator dependency:** Python `jsonschema` 4.26.0 with `FormatChecker` enabled  
**Execution:** Local/manual; no GitHub Actions workflow was added or run.

## Previous validated revision — 21-test baseline

The 21-test result below applies to the earlier exact file hashes listed in that section. It does not cover the latest validator and test-file revisions.

## Latest change — validation pending

- Added a cross-field rule: `last_applied.central_version` cannot be newer than the manifest's `central_standards_version`.
- Added regression cases for a future applied version (rejected) and equal/older applied versions (accepted).
- Updated exact branch file hashes have not yet been revalidated as a complete suite. A local syntax and three-case version-ordering smoke check passed, but this is not a substitute for the full suite.

## Previous exact-branch validation — 21-test baseline

The exact current branch files were fetched from GitHub and copied byte-for-byte into an isolated local test directory. Their Git blob hashes were recomputed locally and matched the GitHub blob SHAs:

- `schema.json`: `0f4a39e73dbe806daf89469b8380244424b5854f`
- `validate_manifest.py`: `c6653c7a562a68d1652f4cc0af45bb6ed04748f3`
- `test_validate_manifest.py`: `3575926d9e1ef1a8c745f6e80fe2f8fef99ac168`

Executed against those hash-matched files:

- `python -m unittest -v`: **21 tests passed; 0 failures**.
- Draft 2020-12 schema meta-validation: PASS.
- Empty 1.1.0 manifest validation with `FormatChecker`: PASS.
- CLI smoke test `python validate_manifest.py schema.json empty-manifest.json`: PASS.
- No GitHub Actions workflow was added or run.

### Exclusion semantics hardened in this revision

- Exclusions are exact literal repository-relative paths; glob metacharacters `*`, `?`, `[`, and `]` are rejected by both the schema and companion validator.
- Exclusions use the same portable path-safety constraints as managed source and target paths, including ASCII control characters and DEL.
- An exclusion is rejected if it is equal to, an ancestor of, or a descendant of any managed target path (case-insensitive comparison).
- Regression tests cover accepted literal exclusions, rejected glob patterns, equal/parent/child overlaps with a managed destination, and control-character rejection across all path fields.

These checks remove ambiguous glob matching semantics and prevent an exclusion from silently negating or partially shadowing an explicitly managed destination.

The test run does not validate GitHub API integration, repository write behavior, filesystem symlink resolution, or a live synchronization operation.

## Earlier revisions — historical evidence

Earlier candidate revisions had a 15-test run and then a 19-test run. Those results apply only to their respective earlier file revisions and are retained as historical evidence, not as the current result.

The candidate was progressively extended to reject malformed repository identifiers, unsafe paths and exclusions, wildcard managed paths, and now wildcard exclusions plus exclusion/managed-destination overlap.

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

**Acceptance:** Not accepted or locked. The latest candidate must receive separate owner review before any migration or replacement of the active schema.
