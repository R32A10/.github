# Synchronization Design Proposal

- Version: proposal for central standards 0.2.0
- Status: design proposal; not implemented or approved for target-repository changes.
- Source of truth: R32A10/.github

## 1. Objective
Distribute only explicitly approved shared standards to selected repositories while preserving local project ownership and preventing silent overwrites.

## 2. Options

### A. GitHub account-level default community health files
**What it does:** GitHub automatically uses a limited set of supported community files when a destination repository has no local equivalent.

**Advantages:** no custom app, no copying, one central update.

**Limitations:** only supported community-health file types; not general documentation or configuration synchronization; behavior can affect multiple account repositories automatically.

**Decision:** keep disabled until exact files and account-wide effects are reviewed and approved. This is not the main synchronization solution.

### B. Template repository
**What it does:** provides starter files when creating a new repository from the template.

**Advantages:** simple and useful for future repositories.

**Limitations:** does not update existing repositories and does not provide controlled ongoing synchronization.

**Decision:** optional future aid for new repositories, not the primary solution.

### C. Manual controlled copying
**What it does:** copy selected files after inspecting a target and reviewing a diff.

**Advantages:** no app or automation credentials; easy to understand and audit.

**Limitations:** repeated manual work; drift and missed updates become more likely as targets grow.

**Decision:** acceptable for the first pilot if it can be done safely; also serves as a fallback.

### D. GitHub App with pull-request-based updates
**What it does:** a narrowly scoped app reads an explicit manifest and proposes changes to selected repositories through branches and pull requests.

**Advantages:** selected-repository installation, least-privilege permissions, review before merge, auditable changes, repeatable updates.

**Limitations:** app creation and installation require setup; credentials and token handling must be secured; implementation and maintenance are more complex.

**Decision:** preferred long-term option, subject to a permission and cost review. Do not create or install the app yet.

### E. Personal access token in a central workflow
**What it does:** a central workflow uses a PAT to write to other repositories.

**Risks:** token scope and lifecycle can be broader and harder to constrain; a leaked token can affect every repository within its permissions.

**Decision:** not recommended when a selected-repository GitHub App can meet the requirement.

## 3. Recommended architecture
1. This repository remains the canonical source for approved shared standards.
2. A manifest lists every enrolled target and every managed path explicitly.
3. Each target is enrolled individually after inspection and owner approval.
4. The update mechanism creates a branch and pull request; it does not push directly to the target default branch.
5. Project-specific files and all unlisted paths remain outside central control.
6. Conflicts stop the update and require review.
7. No deletion is synchronized automatically.
8. No synchronization runs against all account repositories by default.

## 4. Proposed minimum permissions
For a future GitHub App, evaluate only the permissions needed to read repository metadata and contents, create/update a branch, and open a pull request in selected repositories. The likely minimum write permissions are repository contents and pull requests; verify the exact current GitHub permission requirements before implementation.

Install only on explicitly selected repositories. Do not grant organization-wide access or unrelated issue, workflow, administration, secrets, or account permissions unless a documented requirement proves they are necessary and the owner approves.

## 5. Manifest requirements
The manifest must include:
- schema version;
- central standards version;
- target repository full name;
- enrollment state and approval record;
- exact source-to-target path mappings;
- per-path mode and ownership;
- exclusions;
- conflict policy;
- last proposed/applied version and commit;
- validation requirements.

Wildcards and whole-repository mirroring are prohibited.

## 6. Update lifecycle
Inspect target → compare source and target → generate preview/diff → validate → open pull request → owner review/merge → record applied version.

If the target has diverged, stop and report the conflict. Do not overwrite or delete.

## 7. Pilot strategy
Start with one explicitly selected repository and a single low-risk documentation file. Do not select or modify a pilot automatically. The pilot must prove:
- only the approved path is changed;
- local content is preserved;
- a pull request is created instead of a direct default-branch write;
- the diff is understandable;
- failed or conflicting updates stop safely;
- rollback is documented;
- no paid service is enabled.

## 8. Open decisions
- Which repository should be the first pilot?
- Which exact shared files should be managed centrally?
- Should the first pilot use manual copying or proceed directly to a GitHub App?
- Which project-specific exclusions are required?

No target repository is enrolled by this proposal.
