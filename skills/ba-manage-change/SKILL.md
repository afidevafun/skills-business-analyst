---
name: ba-manage-change
description: Handle a change to agreed requirements. Use when scope moves after approval, when a new voice arrives mid build, or when a decision must be recorded.
---

# Manage the change

Requirements change. What goes wrong is not the change, it is the change that arrives as a conversation and leaves no record, so nobody knows what was agreed or what it costs. A change request is short: what changed, why, what it affects, who decided, and what the new version is.

## Use when

- An agreed requirement moves after the brief was approved.
- A new person joins mid build and asks for something different.
- Two documents now describe the same requirement differently.
- A change was made and nobody can say who approved it.

## Do not use when

- The requirement was never agreed. That is elicitation, not a change.
- The question is a defect against an agreed criterion. That is a bug, and it goes back to whoever built it.

## What this skill does not do

It does not decide whether the change is worth it, does not estimate the cost in engineering days, and does not re-plan the release. It records the change, its impact, the decision and the version, and it stops the work until a named person decides.

## Step 1: Write the change as a difference

```markdown
# Change C-003

Requested by: A. Rahma, 2026-12-22
Requirement: R-004
## What the agreed version says
A fee of 2 percent applies when payment is more than 10 days late.
## What is now asked
The fee applies only when the invoice is above 500.00.
## Why
Small invoices cost more to chase than the fee brings in.
```

A change described as a paragraph of context is a change nobody can compare. The before and after lines are the requirement.

## Step 2: Work out the impact in four places

| Where | Question | Answer |
|---|---|---|
| Criteria | Which acceptance criteria stop being true? | AC-012, AC-013 |
| Stories | Which stories change, split or die? | S-014 changes, S-017 dies |
| Data | Which rules and fields move? | V-003 gains a condition |
| Other requirements | What else depended on the old rule? | The ledger reconciliation assumes every late invoice carries a fee |

The fourth row is the one people miss. A change to one rule usually breaks an assumption in another requirement.

## Step 3: State the cost without inventing it

```markdown
## Cost
- Build: unknown until the team sizes it. Owner: engineering lead, by 2026-12-29.
- Manual work while it waits: the small-invoice chasing continues, about 40 minutes a week.
- If it lands after the release: the ledger reconciliation needs a second change.
```

An invented number in this section becomes a commitment. If nobody has estimated, write unknown and name who will.

## Step 4: Get a decision from the person who owns it

```markdown
## Decision
Decided by: <name>, <role>
Date: <date>
Outcome: approved | rejected | deferred
Condition, if any: <what makes it approved later>
```

A decision made by the team about a business rule is not a decision. A decision made by the decider with no record of the impact is a decision that will be revisited.

## Step 5: Version the artifacts, do not overwrite them

```markdown
R-004 version 1: fee on any late invoice.
R-004 version 2: fee on late invoices above 500.00, approved C-003, 2026-12-22.
```

The old version stays visible. A brief that silently rewrites a requirement has lost the ability to explain why the build changed.

## Exit criteria

- Every change has an id, a requester, a date and the requirement it touches.
- The before and after are written as requirement text, not as narrative.
- The impact is recorded in all four places, including other requirements.
- The cost is either sourced or marked unknown with an owner.
- The decision names the decider, the date and the outcome.
- The affected artifacts carry a new version, and the old one is still readable.
- The brief and the traceability table were updated, or the change is marked as not yet applied.

## Red flags

- A change agreed in a meeting with no written record.
- A change approved by the team for a business rule.
- A requirement silently rewritten so the old version disappears.
- A change with no impact on any criterion, which usually means the criteria were too vague to notice.
- An impact that ignores other requirements built on the old rule.
- A "small change" that has been approved three times this month.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "It is a small change, no need for a record" | Small changes are how a release drifts. The record is one paragraph. |
| "The decider said yes in the corridor" | Then confirm it in one line with a date. A corridor yes is not a version. |
| "We will update the documents at the end" | At the end, nobody remembers which of the four places the change touched. |
| "Recording it slows us down" | Rebuilding a wrongly changed rule is slower, and it happens later. |
