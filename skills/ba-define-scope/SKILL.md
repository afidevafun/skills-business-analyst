---
name: ba-define-scope
description: Fix what is in, out and deferred, with a reason. Use when a request grows, when a release needs a boundary, or when two teams read the same ask differently.
---

# Define the scope

Scope is three lists and a reason per line. What this work includes, what it deliberately leaves out, and what waits for later. The out list is the one that keeps a build from growing, and it is the one people skip.

## Use when

- A request has grown twice and nobody agreed to the growth.
- A release needs a boundary before work is split.
- Two teams describe the same request with different edges.
- Someone asks "is this included?" and the answer is a discussion.

## Do not use when

- The boundary is agreed, written and dated, and the question is a change to it. That is a change request.
- The scope is a whole product with no release. Cut it into a first unit first.

## What this skill does not do

It does not decide what is worth building, does not promise a date, does not split work between teams, and does not design the solution. It records the boundary the decider agreed to, and what falls outside it.

## Step 1: State the outcome in one sentence

```markdown
When this work is done, <who> can <observable thing> without <the cost they carry today>.
```

If the sentence needs "and", it is two outcomes. Two outcomes need two scopes, or a stated order between them.

## Step 2: Build the in list from requirements, not wishes

Each line is a requirement id, a short name and the reason it is in:

```markdown
| In | Requirement | Why it is in this unit |
|---|---|---|
| yes | R-004 Fee applied on late payment | the policy is current and enforced by hand today |
| yes | R-007 Fee shown before confirmation | without it the customer is charged without warning |
```

A line whose reason is "the client asked" is a line to test: ask which outcome it serves.

## Step 3: Build the out list with a reason per line

This is the list that does the work, and it is the same list the brief carries as out of scope. Each exclusion has one of four reasons:

| Reason | Meaning | Example |
|---|---|---|
| Later | Wanted, not in this unit | Fee waivers for long-standing customers |
| Never | Refused, with a decider | Automatic fee reversal without approval |
| Not ours | Belongs to another team or product | The ledger posting itself |
| Unknown | Cannot decide yet, with the question that decides | Whether the fee applies to trial accounts |

"Unknown" is allowed only with the question and the person who answers it. An exclusion with no reason is a wish that the topic will not come up.

## Step 4: Check the boundary against three costs

Before the scope is agreed, put three numbers next to it:

1. **What it costs to build the in list.** If nobody knows, say unknown, and name who will estimate.
2. **What it costs to leave the out list out.** The manual work that continues, in hours per week.
3. **What it costs to be wrong about the boundary.** If the out list turns out to be needed in the same release, what breaks.

A boundary with no cost is a preference.

## Step 5: Get it agreed, in writing

```markdown
# Scope, <unit>

Agreed by: <decider>, <date>
Version: 1
Outcome: <one sentence>

## In
## Out
## Deferred, with the condition that brings it back
## Open questions, with owners
## Change rule: any addition goes through a change request
```

The change rule line is part of the scope, not a separate process. Scope without a change rule is renegotiated at every meeting.

## Exit criteria

- The outcome is one sentence with one observable result.
- Every in line names a requirement and a reason.
- Every out line names one of the four reasons, and "unknown" carries its question and owner.
- The three costs are stated, or marked unknown with who will supply them.
- The decider and the date are recorded, and the version is numbered.
- The change rule is written in the scope itself.
- Nothing in the scope designs the solution.

## Red flags

- An out list with no reasons, or no out list at all.
- "Phase two" used to avoid saying never.
- A scope agreed in a meeting with no written version.
- An in line that no requirement supports.
- A boundary that moves without a change request and a new version.
- Scope written by one team for another team's work.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "Everything is in scope, we will cut later" | Later is after the build started, when cutting costs more than adding. |
| "The out list upsets people" | The out list is the conversation that has to happen. Having it now is cheaper. |
| "We can decide the unknown later" | Then the unknown is a risk with no owner, and it lands on whoever is building. |
| "The client will not accept a boundary" | A client who accepts no boundary accepts no release date either. |
