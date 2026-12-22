---
name: ba-model-current-state
description: Map how the work runs today, exceptions included. Use before changing a process, when a rule lives in memory, or when two steps disagree.
---

# Model the current state

You cannot change a process you have not written down. The current state model is the steps as they actually run, who does each one, what goes wrong, and what people do when it does. It is not the documented process, and the difference between them is the most useful thing in the model.

## Use when

- A process is about to change, and nobody has written down how it runs now.
- A rule is enforced by one person's memory or by a spreadsheet nobody else understands.
- Two descriptions of the same process disagree.
- A handoff loses information and nobody knows where.

## Do not use when

- The work is a new process with no current version.
- The question is about a future design. That is a solution, and this role does not decide it.

## What this skill does not do

It does not redesign the process, does not choose a tool, does not decide which steps to automate, and does not judge whether the current process is efficient. It records what happens, with counts and exceptions, so a decision can be made on facts.

## Step 1: Choose the unit and its boundary

A process model needs a start and an end that everyone accepts:

```markdown
Start: an order is confirmed by the customer.
End: the money is reconciled in the ledger, or the order is cancelled.
Owner of the process: <name>
Volume: <per day or week, with the source of the number>
```

Without a volume the model cannot say which exception matters. Without a boundary the model grows until it covers the company.

## Step 2: Walk it with the people who do it

Sit with the person, not with the policy. Ask them to narrate the last real case, then a case that went wrong.

Record each step as:

```markdown
| # | Step | Who does it | What they use | Time | What they check |
|---|---|---|---|---|---|
| 1 | Confirm the order | Sales | the order form | 2 min | the price matches the quote |
```

The "what they check" column is where the rules hide. A step with a check is a decision, and decisions need a table later.

## Step 3: Catch the exceptions

Ask for three kinds of case, every time:

1. **The last case that went wrong.** It names the real failure, not a hypothetical one.
2. **The case that needs a person to say yes.** It names the rule and who holds it.
3. **The case that happens once a month.** It names the workaround, which is the cost nobody measures.

```markdown
| Case | How often | What happens now | Cost |
|---|---|---|---|
| Price changed after the quote | weekly | sales calls finance for an override | 20 min per case |
| Customer with two accounts | monthly | support merges by hand | 1 hour, errors possible |
```

A model with no exceptions is a model of a process that does not exist.

## Step 4: Count the handoffs

Every handoff is where information gets lost or delayed. List them, with the medium and the delay:

| From | To | Medium | Typical delay | What is lost |
|---|---|---|---|---|
| Sales | Finance | email with a spreadsheet | a day | the discount reason |

A handoff with no named receiver is a queue. Say so.

## Step 5: Separate what is written from what happens

```markdown
## Documented rule
Returns are accepted within 30 days.

## Observed practice
Returns are accepted within 30 days unless the customer calls, in which case the limit is whatever the agent decides.

## The difference, and who owns it
The rule has no named exception. The practice has one. Ask the policy owner which is intended.
```

That paragraph is the artifact's most valuable output. Do not smooth it over.

## Exit criteria

- The start, the end, the owner and the volume are written.
- Every step names who does it, what they use and what they check.
- At least three real exceptions are recorded, with a frequency and a cost.
- Every handoff is listed with its medium, its delay and what gets lost.
- Documented rule and observed practice are shown separately, with the gap named.
- Every number has a source, or is marked as an estimate.
- Nothing in the model proposes a change.

## Red flags

- A model built from a policy document alone.
- Steps with no exceptions in a process that must have some.
- A volume figure with no source.
- A handoff nobody owns.
- A model that is really a wish for the future process.
- Counting time in the model without saying who measured it.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The process is documented, use that" | The document says what should happen. The model needs what does. |
| "Exceptions are edge cases" | They are where the cost, the workaround and usually the requirement live. |
| "The volume is obvious" | Obvious numbers are wrong often enough that a source is cheaper than a rebuild. |
| "We will model the future state directly" | Then nobody knows what the change replaces, and the old workaround survives it. |
