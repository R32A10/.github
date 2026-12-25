# Changelog

All notable changes to the central R32A10 GitHub standards are recorded here.

## [0.4.0] - 2026-12-25
### Added
- Reusable, project-neutral Project Continuity & Handoff Template for preserving context and resuming work across new conversations.

### Clarified
- The template is locked only as a central reusable baseline. Each project must customize, review, approve, and register its own independent copy.
- Publishing the template does not enroll, synchronize, or modify any target repository.

## [0.3.0] - 2026-12-23
### Added
- Draft JSON Schema for explicit synchronization target and path allowlisting.
- Empty synchronization manifest; no repositories are enrolled.

### Clarified
- Manifest creation does not authorize or enroll any target repository.
- JSON Schema Draft 2020-12 meta-schema validation and positive/negative test cases were executed; four authorization/path/uniqueness gaps were identified, so schema 1.0.0 remains unaccepted.
- A hardened schema 1.1.0 candidate and regression tests are under separate draft review; the active root schema and manifest remain unchanged.

## [0.2.0] - 2026-12-23
### Added
- Initial standards audit and gap report.
- Documentation of personal-account .github repository behavior.
- Synchronization design proposal comparing native defaults, templates, manual copying, GitHub Apps, and PAT-based workflows.
- Staged implementation roadmap with approval gates and pilot acceptance criteria.

### Clarified
- Account-level default community health files are not general-purpose file synchronization.
- Adding supported default files may affect multiple owned repositories without modifying their Git histories.
- No target repository is enrolled or changed by this release.

## [0.1.0] - 2026-12-23
### Added
- Initial public central standards baseline.
- Global repository rules and project-independence safeguards.
- Change-control and approval boundaries.
- Security and Actions policies.
- GitHub collaboration workflow and AI-assisted work instructions.
- Synchronization policy design baseline.
- Versioning and changelog conventions.

### Not included
- No existing project repository was modified.
- No synchronization app, workflow, token, or secret was created.
- No target repository was enrolled.
- No central policy has been declared locked.
