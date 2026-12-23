# GitHub Special Repository Behavior

## Why this repository is special
GitHub recognizes a repository named .github owned by a personal account or organization. Some supported files in it can provide defaults to other repositories owned by that account.

This is not a general-purpose file synchronization feature.

## Account-level default community health files
For an eligible personal account, the .github repository must be public to provide default community health files.

GitHub may use supported default files for repositories owned by the account, regardless of whether the destination repository is public or private, when that destination does not provide its own corresponding file.

Supported defaults include selected community files such as:
- CONTRIBUTING.md
- CODE_OF_CONDUCT.md
- SECURITY.md
- SUPPORT.md
- issue and pull-request templates and their supported configuration
- supported vulnerability-report form files

The exact supported types and required paths are defined by GitHub and may change. Check the current official documentation before relying on a particular file type.

## Precedence and behavior
For supported files that allow multiple locations, GitHub checks the destination repository's .github directory, then its root, then its docs directory. If no corresponding destination file exists, GitHub may use the account-level default.

Default community health files are not copied into the destination repository. They do not appear in its file browser or Git history.

## What does not automatically propagate
A file does not become an account-wide setting simply because it is committed to this repository. In particular:
- arbitrary Markdown policy documents are not automatically copied;
- workflow files do not automatically configure other repositories;
- dependabot.yml, CODEOWNERS, and similar repository configuration are not automatically enabled account-wide by placing them here;
- the central documents in this repository are not a substitute for an explicit synchronization mechanism.

Some organization-only capabilities, such as organization workflow templates or organization profile features, must not be assumed to apply to this personal account.

## Safety rule for R32A10
Adding a supported default community health file here may change what GitHub displays or uses for multiple R32A10 repositories without editing those repositories. Therefore:
1. Do not add account-wide default community files as a side effect of general documentation work.
2. First inspect whether each destination already has its own file.
3. Explain the account-wide effect and list the exact files that would become defaults.
4. Obtain explicit approval before enabling that behavior.
5. Preserve project-specific files and their precedence.

## Official references
- GitHub Docs: About .github directories and repositories
- GitHub Docs: Creating a default community health file
