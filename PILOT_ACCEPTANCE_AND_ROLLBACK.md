# Controlled Synchronization Pilot — Acceptance and Rollback Protocol

**Status:** Draft protocol only. It authorizes no synchronization, enrollment, permission change, or target-repository write.
**Scope:** One explicitly approved repository and an exact allowlist of paths. The current BaziSazi documentation-reference PR is not evidence that a synchronization engine or copy workflow has been tested.

## 1. Preconditions — all required
- [ ] Owner identifies the target repository and confirms its default branch.
- [ ] Owner approves the exact source path(s), destination path(s), and operation mode.
- [ ] The target's current content, file existence, blob SHA, and relevant commit SHA are recorded.
- [ ] Exclusions and non-managed paths are listed.
- [ ] The proposed method, required permissions, and rollback procedure are approved.
- [ ] The target working tree and branch state are inspected for uncommitted or concurrent changes where applicable.
- [ ] The pilot can be performed without enabling a paid service or exposing credentials.

If any item is missing, stop before creating or modifying a target branch.

## 2. Read-only baseline
For each allowlisted path, record:
- target repository and branch;
- exact source and destination path;
- whether the destination exists;
- current destination blob SHA and content hash, if it exists;
- source version and content hash;
- exclusions checked;
- timestamp and operator;
- commit SHA used as the comparison baseline.

Do not infer authorization from a repository being visible to the connector or from a manifest entry in draft state.

## 3. Dry-run and conflict rules
- Produce a deterministic preview of every proposed addition, update, or no-op.
- Show the complete diff before any write.
- Confirm that every changed path is on the approved allowlist.
- Treat an existing destination with different content as a conflict unless the owner explicitly approves its replacement after reviewing the diff.
- Re-read the target immediately before applying. If its branch tip or destination blob SHA differs from the recorded baseline, stop and regenerate the preview.
- Reject absolute paths, traversal, ambiguous separators, symlink escapes, and any resolved path outside the target repository root.
- Never follow symlinks to write outside the repository.
- No deletion, rename, recursive directory mirroring, wildcard ownership, or direct write to the default branch is allowed.

## 4. Application and review
- Apply only the approved path changes on a dedicated branch.
- Open a pull request; do not push directly to the target default branch.
- The PR must list the approved paths, source version, baseline commit, before/after hashes, exclusions, validation results, and rollback instructions.
- Verify the PR changed-file list against the allowlist. Any extra path is an automatic failure.
- Require owner review and merge approval. Creating a PR is not equivalent to owner acceptance.

## 5. Required negative tests
Before considering the mechanism safe, demonstrate that it stops without writing when:
- approval is absent or does not match the repository/path;
- a target path is outside the allowlist;
- a target file has diverged from the reviewed baseline;
- the branch tip changes after preview;
- a path attempts traversal or absolute-path escape;
- a symlink points outside the repository;
- a duplicate or overlapping destination is present;
- the proposed operation includes deletion;
- the preview contains an unexpected file.

Record the observed result and evidence for each test. A simulated test must be labelled as simulated; it cannot be reported as a live GitHub integration test.

## 6. Rollback
- Before merge: close the PR and delete only the pilot branch if the owner approves branch cleanup. The target default branch remains unchanged.
- After merge: prepare a separate revert PR that reverses only the pilot commit(s); inspect its diff and obtain owner approval before merging.
- Never reset or force-push the target default branch as a rollback method.
- Preserve the original baseline commit, blob hashes, PR URL, merge/revert commit IDs, and verification evidence.
- If a revert would overwrite later legitimate edits, stop and resolve manually with the owner.

## 7. Acceptance criteria
The pilot passes only when all of the following are evidenced:
1. Only explicitly approved paths were proposed and changed.
2. No project-specific content or unlisted path was altered.
3. Conflicts and all required negative tests stop safely without writes.
4. The preview exactly matches the resulting PR diff.
5. The PR is reviewable and no direct default-branch write occurred.
6. Rollback is demonstrated or, before merge, the pre-merge close-and-cleanup procedure is verified.
7. No paid service, new credential, broad permission, or account-wide behavior was enabled.
8. The owner explicitly accepts the evidence.

A documentation link/reference PR alone does not satisfy these synchronization acceptance criteria. No stage is locked until all applicable criteria and evidence are complete.
