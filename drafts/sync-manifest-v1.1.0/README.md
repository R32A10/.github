# Draft: Sync Manifest Schema 1.1.0

This directory contains a **proposal only**. It does not replace the active root-level `SYNC_MANIFEST_SCHEMA.json` and does not enroll any repository.

## Contents

- `schema.json`: Draft 2020-12 schema with conditional approval requirements and portable relative-path constraints.
- `validate_manifest.py`: Runtime validation for rules that are awkward or unsuitable to express in JSON Schema, including case-insensitive duplicate repository detection and duplicate/overlapping managed target paths within each repository.
- `test_validate_manifest.py`: Positive and negative regression tests.

## Run locally

Requires Python 3.10+ and `jsonschema[format]`:

```sh
python -m pip install 'jsonschema[format]>=4.18,<5'
python -m unittest -v
python validate_manifest.py schema.json /path/to/manifest.json
```

Run the commands from this directory. The active manifest at the repository root uses schema version 1.0.0, so it is intentionally not accepted by this draft 1.1.0 schema until a separately reviewed migration is approved.

## Safety and non-goals

- No GitHub Actions workflow or automated sync has been added.
- No repository is enrolled.
- No target repository or path is authorized by this draft.
- No automatic deletion is permitted.
- Runtime validation is necessary but not sufficient for safe file application. A future sync implementation must also normalize and resolve paths against the target repository root, reject symlink escapes, re-check current target content, stop on conflicts, and produce a reviewable diff before any write.
- This draft is not accepted or locked. It must pass its regression tests and receive separate owner review before replacing the active schema.
