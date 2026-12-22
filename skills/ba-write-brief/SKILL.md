---
name: ba-write-brief
description: Write the one brief a team works from. Use when a request is approved, when two documents disagree, or when work needs a start line.
---

# Write the brief

The brief is the document a team builds from and a decider approves. It is short, it is numbered, and everything in it can be traced to a requirement or a criterion. When two documents disagree, the brief is the one that counts.

## Use when

- A requirement set is agreed and the work needs a single starting document.
- Two documents describe the same work differently.
- A team is about to start and nobody can say what is in and what is not.
- A release needs a boundary that a decider has signed.

## Do not use when

- The requirements are not written yet. The brief summarises them; it does not invent them.
- The document is a project plan with dates, people and budget. That is someone else's document, and this role does not own it.

## What this skill does not do

It does not decide what to build, does not design a solution, does not estimate the work, does not set a price and does not approve itself. It assembles the agreed inputs into one document and states what remains open.

## Step 1: Collect the inputs first

A brief written without these is a guess with headings:

| Input | From | What it gives the brief |
|---|---|---|
| Stakeholders | `requirements/stakeholders.md` | The decider and the affected groups |
| Requirements | `requirements/stories.md` or elicitation notes | The numbered requirements |
| Criteria | `requirements/acceptance.md` | The test for each requirement |
| Scope | `requirements/scope.md` | The in, out and deferred lists |
| Priority | `requirements/priority.md` | The order and the rule behind it |
| Open questions | every artifact | What is still undecided, with owners |

If an input is missing, the brief says so in its open questions rather than filling the gap with prose.

## Step 2: Use the fixed shape

The shape is fixed because the check reads it:

```markdown
# Brief: <the work, in six words>

- Version: 1
- Date: 2026-12-22
- Decider: <name, role>
- Status: draft

## Purpose
## Scope
## Out of scope
## Stakeholders
## Requirements
## Acceptance criteria
## Priority
## Risks
## Open questions
```

Nine sections. A section that does not apply says "None." and why. Deleting a section makes the brief fail the check, which is the intended outcome: the reader needs to know that the question was asked.

## Step 3: Write each section to one rule

| Section | Rule |
|---|---|
| Purpose | One outcome, in one sentence, with a value or a state a reader can see |
| Scope | What is in, each line tied to a requirement |
| Out of scope | Each line ends with `(later)`, `(never)`, `(not ours)` or `(unknown` and the question that closes it |
| Stakeholders | The decider first, then the affected groups with a count |
| Requirements | `- R-001: ` and a sentence. One requirement per line |
| Acceptance criteria | `- AC-001: Given ..., when ..., then ... Covers R-001.` with a value in every `then` |
| Priority | Four lines or fewer, each starting with must, should, could or won't, and a reason |
| Risks | What could make the outcome false, and who watches it |
| Open questions | Each line ends with `owner: <name>` |

## Step 4: Keep the numbers honest

- Requirements are numbered once and never renumbered. A deleted requirement leaves its id unused, so old references stay meaningful.
- A requirement that changes gets a new version in the change record, and the brief shows the version it was written against.
- A criterion that covers two requirements names both.
- An open question that is really a decision goes to the decider, not into the brief as a question that waits.

## Step 5: Run the check before sending

```
python3 skills/ba-verify-brief/scripts/verify_brief.py requirements/brief.md
```

Paste the output with the brief. A brief sent for approval with no check output is a draft, whatever its status line says.

## Step 6: Approve, then freeze the version

```markdown
- Version: 2
- Status: approved
- Decider: A. Rahma, finance lead
```

An approved brief changes only through a change request. A brief that is edited after approval without a new version has lost the ability to say what was agreed.

## Exit criteria

- All nine sections are present and none is empty.
- Every requirement has an id, a sentence and at least one criterion.
- Every criterion has a value and names the requirement it covers.
- Every out of scope line has one of the four reasons.
- Every open question has an owner.
- The check has been run on this version and its output is attached.
- The decider, the date and the version are written, and the status is draft or approved.
- Nothing in the brief designs a solution, estimates effort or sets a price.

## Red flags

- A brief with a purpose sentence made of adjectives.
- Requirements that appear only in the brief, with no source artifact.
- Criteria written to match a build that already happened.
- An approved status with no check output.
- Two versions with the same number.
- A brief that grew past four pages: it is absorbing the plan and the design.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The team knows what to do, the brief is paperwork" | The brief is what a new team member reads, and what the decider signs. Both need it in writing. |
| "We will fill the open questions as we go" | Then they are decisions taken by whoever builds first, not by the decider. |
| "The check is for the final version" | The check is cheapest on the version being approved, before anyone has read it. |
| "Approved means we can adjust the wording" | Wording is the requirement. Change it through a change request, with a new version. |
