# Security Rules

## Never commit
Do not commit access tokens, passwords, private keys, signing keys, certificates, recovery codes, session cookies, database credentials, private API keys, production connection strings, private user data, financial records, personal identifiers, or confidential business information.

Use obvious placeholders in examples. Never use a real credential, even temporarily.

## Secrets handling
- Store secrets only in an explicitly approved secret manager or repository/environment secret facility.
- Do not print secrets in logs, issues, pull requests, commits, or reports.
- Do not copy secrets between projects.
- Rotate exposed credentials; deleting visible text alone does not make an exposed credential safe.

## Least privilege
Grant only permissions needed for a defined task. Prefer repository-scoped and read-only access where possible. Review application installation scope and permission changes before approval.

## Public repository review
Before publishing, check for credentials, personal information, internal hostnames, private endpoints, proprietary project data, and accidental file inclusion. Public content may be copied and retained by others.

## Workflow safety
Prefer trusted, maintained actions. Pin third-party actions to immutable commit SHAs where practical. Use minimum token permissions. Treat external pull-request content and workflow inputs as untrusted. Do not expose secrets to code from untrusted forks or pull requests.

## Incident response
If sensitive content is exposed: stop further publication where safe; revoke or rotate the credential; assess affected systems; remove exposed content from active branches while recognizing history, forks, caches, and clones may retain it; record corrective actions without reproducing the secret.

Report suspected vulnerabilities privately through an appropriate owner-controlled channel.
