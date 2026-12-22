---
name: ba-write-acceptance
description: Write criteria that pass or fail, never a mood. Use when a requirement has no test, when a build is argued about, or before work starts.
---

# Write acceptance criteria

An acceptance criterion is a check someone can run and get yes or no. Not "works well", not "user friendly". If two people can read the criterion and disagree about whether it passed, it is not a criterion.

## Use when

- A requirement has no test attached.
- A build is done and the argument is about whether it is done.
- A criterion says "fast", "correct" or "intuitive".
- Two teams built against the same requirement and produced different results.

## Do not use when

- The question is how to test it technically. That is the tester's design.
- The criterion would decide a design. Write the requirement, then the criterion.

## What this skill does not do

It does not write test code, does not choose a testing tool, does not estimate the work, and does not decide whether a build passed. It writes the criteria the build will be judged against, in a form that leaves no room for taste.

## Step 1: Write each criterion in the same three parts

```markdown
Given <a starting state a reader can arrange>
When <one action>
Then <one observable result, with a value>
```

Rules that make the three parts do their job:

- **Given** names a state, not a history: "an order with a confirmed quote", not "the customer has been with us for a year".
- **When** is one action by one actor.
- **Then** is observable from outside: a value, a message, a state, a count. Not "the system understands".

## Step 2: Give every criterion an id and a requirement

```markdown
### AC-012
- Requirement: R-004
- Given a confirmed order with a quote of 100.00
- When the payment arrives 12 days after the due date
- Then the invoice shows a fee of 2.00 and the ledger shows 102.00
- Checked by: finance lead, on the staging data
```

The link to the requirement is what makes traceability possible later. A criterion with no requirement is either a test of something nobody asked for, or a requirement in disguise.

## Step 3: Cover the four cases, not just the happy one

For each requirement, write criteria for:

| Case | What it proves |
|---|---|
| The normal path | The feature does what it was asked |
| The boundary | 30 days means day 30 and day 31 behave as stated |
| The failure | A missing value, a timeout, a duplicate, an empty list |
| The refusal | A case the system must reject, with the message and the state after |

A requirement with only a normal-path criterion is a requirement whose failure nobody designed.

## Step 4: Make the values real

A criterion with a placeholder value cannot fail:

```markdown
Bad:  Then the fee is applied correctly.
Good: Then the fee is 2.00 for an invoice of 100.00 paid 12 days late.
```

If the value is not known, the criterion is not written yet. Ask the policy owner, or mark the criterion blocked with the question.

## Step 5: Check each criterion against five tests

| Test | Question |
|---|---|
| Observable | Can someone see the result without reading the code? |
| Single | Does it check one thing, so a failure means one failure? |
| Repeatable | Would the same starting state produce the same result tomorrow? |
| Independent | Does it pass or fail without depending on another criterion? |
| Owned | Is there a named person who will run it, and when? |

A criterion that fails the first test is a wish. A criterion that fails the third is a coin flip.

## Exit criteria

- Every criterion has an id, a requirement link, and the three parts.
- Every value is concrete: a number, a message text, a count, a state.
- Each requirement has at least one normal, one boundary and one failure criterion.
- Refusals state the message and the state the system is left in.
- Each criterion passes the five tests, or is marked blocked with its question.
- The owner of the check and the moment it runs are written.
- Nothing in the criteria decides a design or a tool.

## Red flags

- "Works as expected" as a criterion.
- Criteria that restate the requirement in other words.
- A normal-path-only list.
- A boundary with no numbers on either side.
- A criterion that needs a specific person to interpret it.
- Criteria written after the build, to match what was built.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The tester will work out the details" | The tester will invent the details, and the requirement will be whatever they invented. |
| "The happy path is the requirement" | The failures are where the support tickets come from. |
| "Writing the values takes too long" | One question to the policy owner is shorter than the argument after the build. |
| "We will write criteria once the design settles" | Then the design settles the requirement, which is backwards. |
