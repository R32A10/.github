# Project Continuity & Handoff Template

**Document type:** Reusable project template  
**Template version:** 1.0  
**Status:** Registered and locked as a generic template in the R32A10 central standards repository  
**Scope:** Optional adoption by independent R32A10 project repositories  
**Customization:** Required before project-specific use

---

## 1. Purpose

This template provides a consistent way to preserve project context when work moves between separate ChatGPT conversations or other AI-assisted work sessions.

A new conversation should not mean restarting the project, repeating known decisions, or relying on incomplete conversational memory. Important project information must be recoverable from the project's own authoritative repository.

This is a living handoff document, not merely a static project introduction. It should preserve the project's identity, rules, decisions, current state, significant history, open work, and exact next action.

## 2. Quick-start instruction for a new conversation

A project owner may start a new conversation with a short instruction such as:

> Continue **[PROJECT NAME]** using its project continuity and handoff document in the official repository. Read the latest version of that document and the live project references it identifies, verify the actual repository state, and continue from the latest valid checkpoint.

The assistant must then:

1. Identify the exact project repository and reference branch.
2. Read the latest continuity document from that repository.
3. Read the current project rules, roadmap, status, and other references identified by the document.
4. Verify important claims against current files, commits, test evidence, and repository state.
5. Identify changes made after the last handoff update.
6. Recover the latest valid checkpoint, pending work, blockers, and next action.
7. Continue without asking the owner to repeat information already available in authoritative project records.
8. Ask only when an owner decision, missing access, essential missing information, or explicit approval is genuinely required.

This document is a starting point for context recovery. It does not replace reading live project files. If the repository or a required source cannot be accessed, the assistant must state that limitation and must not invent the missing state.

## 3. Project identity

Complete this section independently for each adopting project.

| Field | Project-specific value |
|---|---|
| Project name | [PROJECT NAME] |
| English name | [ENGLISH NAME, IF USED] |
| Official repository | [OWNER/REPOSITORY] |
| Reference branch | [BRANCH] |
| Project purpose | [SHORT DESCRIPTION] |
| Main documentation directory | [PATH] |
| Project rules | [PATH] |
| Official roadmap | [PATH OR NOT APPLICABLE] |
| Current status record | [PATH] |
| Decision records | [PATH OR NOT APPLICABLE] |
| This continuity document | [PATH] |

### Project independence

Each project remains independent in its product scope, requirements, roadmap, architecture, source code, technology choices, release decisions, secrets, infrastructure, documentation, and decision history.

A shared GitHub account or adoption of this template does not make projects interdependent. Do not copy project-specific information from another repository unless the owner explicitly requests and approves it.

## 4. Authoritative references and precedence

List the project's actual authoritative documents. The following is a suggested order, not a mandatory directory structure:

1. Project-specific rules and owner-approved constraints.
2. Official roadmap and scope definitions.
3. Execution plan and acceptance criteria.
4. Quality assurance and test plans.
5. Architecture, design, and technical specifications.
6. Approved product and technical decisions.
7. Current project status.
8. This continuity and handoff document.
9. Relevant implementation files, tests, issues, and release records.

When sources conflict:

- Inspect their current contents, dates, versions, and relevant commit history.
- Prefer current repository evidence over an outdated summary.
- Preserve explicit owner-approved decisions unless the owner changes them.
- Do not silently resolve an owner-level decision conflict.
- Record verified corrections in the appropriate project documents.
- Distinguish an old but historically accurate record from the current state.

The project owner may define a different precedence order in the project's own rules.

## 5. Collaboration and execution rules

Replace or extend these baseline rules to fit the adopting project.

### 5.1 Continue from the latest valid checkpoint

- Treat "continue" as an instruction to resume work, not merely provide a status report.
- Do not repeat completed work without a concrete reason.
- Do not ask for information already present in accessible project records.
- Preserve unfinished work and its exact state.
- Follow the official project roadmap where one exists.
- Do not invent stages, phases, tasks, approvals, or completion states.

### 5.2 Keep execution moving

Work through dependent tasks in a coherent sequence where safe and practical. Stop only when a real owner decision, required approval, unavailable access, user action, or material risk prevents further progress.

A report or proposed plan is not a substitute for performing authorized work.

### 5.3 Accuracy and evidence

- Separate verified facts, proposals, assumptions, and unresolved decisions.
- Never report an unrun test as passed.
- Never report an unregistered change as committed.
- Never describe partial work as complete.
- Never claim a stage or phase is locked without satisfying its defined criteria and recording the evidence.
- State uncertainty explicitly instead of guessing.

### 5.4 Approval, registration, and lock are distinct

These terms must not be conflated:

- **Approval:** the authorized project owner accepts a decision or content.
- **Registration:** the approved content is written to the designated project repository.
- **Verification:** the registered result is reread or otherwise checked against the intended result.
- **Lock:** the defined scope is declared final only after its applicable acceptance criteria and required evidence are complete and the owner has authorized the lock.

Registration does not automatically mean approval or lock. A document lock does not automatically lock a roadmap phase, implementation, or test process.

## 6. Repository and documentation change procedure

Before changing project files:

1. Confirm the target repository, branch, and exact path.
2. Read the current file and obtain its current revision or SHA where applicable.
3. Inspect nearby documentation and check for conflicts.
4. Confirm that the requested change is within the owner's authorization.
5. Make the smallest coherent change.
6. Preserve unrelated project content and history.
7. After writing, reread the file from the repository.
8. Verify the actual content, branch, and commit.
9. Update the project's status and this handoff document when the change materially affects project state.
10. Report evidence and any incomplete validation.

A useful change report includes the repository, branch, path, commit identifier, verification result, and remaining limitations.

Do not modify other repositories merely because they belong to the same owner or have adopted this template.

## 7. Project overview

Describe the project in plain language so a new assistant can identify it correctly.

Include, as applicable:

- The problem the project solves and its primary objective.
- Intended users or stakeholders.
- Current scope and planned capabilities.
- Explicit exclusions and deferred capabilities.
- Important product, legal, technical, operational, or budget constraints.
- Dependencies that materially affect the project.

Keep detailed specifications in their proper project documents. This section is a concise orientation, not a replacement for them.

## 8. Technical baseline and decisions

Record important technical facts and decisions, including their status.

| Area | Current value or decision | Status | Reference |
|---|---|---|---|
| Platform | [VALUE] | [CONFIRMED / PROPOSED / OPEN / RETIRED] | [PATH] |
| Languages and frameworks | [VALUE] | [STATUS] | [PATH] |
| Architecture | [VALUE] | [STATUS] | [PATH] |
| Data storage | [VALUE] | [STATUS] | [PATH] |
| Infrastructure | [VALUE] | [STATUS] | [PATH] |
| Build and release | [VALUE] | [STATUS] | [PATH] |
| Testing | [VALUE] | [STATUS] | [PATH] |
| Security constraints | [VALUE] | [STATUS] | [PATH] |
| Cost constraints | [VALUE] | [STATUS] | [PATH] |
| Open technical decisions | [VALUE] | [OPEN] | [PATH] |

Do not present a proposal, experiment, or conditional option as a confirmed decision.

## 9. Roadmap and work structure

If the project has a roadmap, identify its authoritative file and preserve its established hierarchy and numbering.

Possible structures include stages, phases, parts, milestones, issues, or tasks. Use the project's actual structure; do not create a parallel roadmap in this handoff document.

The continuity document summarizes progress and points to the roadmap. It does not independently redefine scope, sequence, or acceptance criteria.

## 10. Current state and significant history

Keep the current state concise and evidence-based.

**Current stage / phase / milestone:** [VALUE]  
**Last completed scope:** [VALUE]  
**Work in progress:** [VALUE]  
**Remaining work:** [VALUE]  
**Known blockers:** [VALUE OR NONE]  
**Pending owner decisions:** [VALUE OR NONE]

Record material events in an append-only history:

| Date | Event | Action | Result | Evidence/reference |
|---|---|---|---|---|
| [DATE] | [EVENT] | [ACTION] | [RESULT] | [PATH / COMMIT / TEST] |

Do not copy every conversational exchange. Preserve decisions, meaningful changes, failures that should not be repeated, approvals, test evidence, and other information needed to continue accurately.

## 11. Critical decisions and do-not-forget constraints

Record items whose omission could cause a wrong or unsafe action:

- Explicit owner decisions and rejected alternatives.
- Changes that require prior approval.
- Prohibited or deferred actions.
- Security, privacy, and data-preservation requirements.
- Budget and paid-service restrictions.
- Known failure modes and mistakes that must not be repeated.
- External dependencies and access limitations.
- Any project-specific rule that overrides a general recommendation.

Keep this section current and refer to the authoritative detailed record where possible.

## 12. Exact continuation checkpoint

Update this section at the end of each meaningful work period.

**Last verified state:**  
[Describe the actual state and how it was verified.]

**Last completed action:**  
[Describe the action and its result.]

**Relevant files and references:**  
[List exact repository paths, commits, issues, or test records.]

**Open work:**  
[List the remaining tasks and their actual status.]

**Current blocker:**  
[Describe the blocker, or state "None".]

**Next action:**  
[State the single concrete next action or the ordered next actions.]

**Owner action or approval required:**  
[Specify exactly what is needed, or state "None".]

The next conversation should verify this checkpoint against the live repository before acting. If newer evidence changes the state, reconcile it and update the checkpoint.

## 13. Append-only event log

Add a new entry for each material event. Do not silently delete or rewrite earlier entries.

### Event [NUMBER] — [TITLE]

**Date:** [DATE]

**Owner request or decision:**  
[Summary]

**Actions actually performed:**  
[Actions]

**Files and records changed:**  
[Paths]

**Registration evidence:**  
[Commit SHA or other verifiable reference]

**Verification:**  
[Passed / Failed / Partial, with evidence]

**Outcome and remaining limitations:**  
[Exact result]

**Next checkpoint:**  
[Next action]

Record unsuccessful and partial attempts too. This prevents future conversations from repeating failed approaches or mistaking incomplete work for success. Correct historical inaccuracies transparently while preserving the audit trail.

## 14. Instructions for future assistants

When continuing this project:

1. Identify the project from its exact repository, not from assumptions or a similarly named project.
2. Read this document from the latest repository revision.
3. Read the authoritative project documents it references.
4. Verify current state against live repository evidence.
5. Carry forward owner decisions, constraints, and known failures.
6. Do not ask the owner to repeat information already available.
7. Do not invent identifiers, status, approvals, tests, or completion claims.
8. Continue from the latest valid checkpoint.
9. Make only authorized changes.
10. Update project status and this handoff record after material progress.
11. Reread and verify registered changes.
12. Report actions, evidence, blockers, and the next step concisely.

## 15. Adoption procedure

To adopt this template in another repository:

1. Copy this template into that project's documentation area.
2. Choose a project-appropriate filename, document identifier, and version.
3. Complete the project identity and authoritative-reference sections.
4. Add the project's actual collaboration rules and constraints.
5. Link the official roadmap, status record, and decision documents where they exist.
6. Record the current verified state, significant history, and exact next checkpoint.
7. Review the document for project-specific accuracy and remove irrelevant examples or fields.
8. Obtain the project owner's approval.
9. Register it in that project's own repository and verify the committed file.
10. Keep that project's copy updated as work progresses.

Each project owns and maintains its own adopted copy. A change to this central template does not automatically change or authorize changes to any project repository. Adoption, synchronization, and project-specific modifications remain subject to the central repository's change-control rules and the target project's approval.

## 16. Final principle

A new conversation should continue the project, not restart it.

The official project repository is the durable source of truth. This handoff document is the map that helps a future assistant recover the relevant context, verify the current state, respect the owner's decisions, and continue from the correct point.
