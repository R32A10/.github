# GitHub Collaboration Workflow

## Standard work cycle
1. Understand the exact repository, branch, paths, and requested outcome.
2. Inspect relevant files, history, settings, and conventions.
3. Plan the smallest safe change and identify conflicts or approvals.
4. Draft without writing when approval is not yet granted.
5. Register only to the explicitly authorized repository and branch.
6. Validate the resulting diff and run relevant checks.
7. Report commit SHA, changed paths, evidence, and remaining blockers.

## Branches and commits
Respect the repository's existing branch strategy. Do not change the default branch or rewrite shared history without explicit approval. Use clear commit messages and keep unrelated changes separate. Prefer pull requests when shared review is needed.

## Issues and pull requests
Describe the problem, scope, expected behavior, and acceptance criteria. Link evidence without exposing secrets or private data. Do not merge or publish on behalf of the owner without authorization.

## Verification
For documentation-only changes, verify links, paths, headings, policy consistency, and rendered Markdown where practical. For code changes, use the project's own test and build instructions. Never invent test results.

## Project-specific workflows
An approved project workflow remains authoritative for that project unless the project explicitly adopts a central update.
