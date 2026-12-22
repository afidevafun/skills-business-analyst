---
name: ba-write-user-story
description: Write a story a team can size and finish. Use when a backlog holds wishes, when a story hides a project, or when the value is unclear.
---

# Write the user story

A story is a sentence about a person, what they need and why, small enough to finish in a short stretch and clear enough that the team can size it. When a story cannot be sized, the story is not written yet.

## Use when

- A backlog item is a noun with no person in it: "the fee module".
- A story is really a project: three screens, two integrations and a report.
- Nobody can say what the value is, only that it was asked for.
- A story has been carried over three times without being started.

## Do not use when

- The item is a task inside a story, such as a migration or a test setup.
- The question is what to build next. That is priority, and it needs a rule.

## What this skill does not do

It does not decide the design, does not estimate the effort, does not split work between people, and does not decide what is valuable. It writes the item so a team can size it and a decider can judge it.

## Step 1: Use the sentence, then earn it

```markdown
As <a named kind of user>, I need <one capability> so that <the outcome they get>.
```

The template is a starting shape, not a proof. A story passes only when each of the three parts is grounded:

| Part | Grounded by |
|---|---|
| The user | A named group in the stakeholder map, with a count |
| The need | A verbatim line from elicitation, or an observed step in the current state |
| The outcome | A change the user can see, in their words |

A story whose "so that" is "so that the system is consistent" is written for the system, not a person.

## Step 2: Cut it until it can be sized

A story is too big when any of these are true:

- It needs more than one acceptance criterion set.
- It spans more than one screen or one endpoint.
- It cannot be finished without another story being finished first.
- The team's estimate is a range wider than the work itself.

Cut along the outcome, not along the layers:

```markdown
Too big: As a finance clerk, I need late fees handled so that revenue is correct.
Cut:   1. As a finance clerk, I need the fee shown before I confirm, so that I do not charge by surprise.
       2. As a finance clerk, I need the fee posted to the ledger, so that the month closes without a manual entry.
       3. As a finance clerk, I need a fee waived with a reason, so that long-standing customers are not punished.
```

Cutting by layer (screen, then API, then data) produces three stories that deliver nothing alone.

## Step 3: Apply the six checks

| Check | Question | Fails when |
|---|---|---|
| Independent | Can it ship without the others? | It needs three stories to show anything |
| Negotiable | Is the how still open? | The story names the screen and the field |
| Valuable | Does a named user get something? | The value is internal tidiness |
| Estimable | Can the team put a size on it? | The unknowns are in the story, not in a question |
| Small | Does it fit one short stretch of work? | The estimate keeps growing |
| Testable | Do the criteria pass or fail? | The criteria are adjectives |

A story that fails Estimable needs a question answered, not a bigger estimate.

## Step 4: Keep the story next to its criteria

```markdown
### S-014 Fee shown before confirmation
- User: finance clerk, 6 people, from the stakeholder map
- Need: "by the time we find out, the customer has already called twice"
- Outcome: the clerk sees the fee before confirming, and can stop
- Criteria: AC-020, AC-021, AC-022
- Not in this story: waivers, ledger posting
- Open question: does the fee show for trial accounts (owner: policy lead)
```

The "not in this story" line is what keeps the next conversation short.

## Exit criteria

- Every story names a user group with a source, a need with a quote or an observed step, and an outcome the user can see.
- Every story links to its acceptance criteria.
- Every story passes the six checks, or carries the question that blocks it and its owner.
- Every story states what is not in it.
- No story contains a design decision that the team has not been asked to make.
- The split, if there was one, is by outcome, and the order between the parts is written.

## Red flags

- A story with "the system" as the user.
- A story that names the screen, the field and the endpoint.
- A story with no criteria link.
- An estimate that doubles at every planning session.
- A story carried over three times: it is a project.
- A "so that" that no user would say.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The team can figure out the value" | Then the team will also decide it, and the decider will disagree later. |
| "It is one feature, keep it whole" | One feature that ships in three months is three stories that ship in three weeks. |
| "The template is enough" | The template is a shape. The grounding is the work. |
| "We will split it when we start" | Starting is when splitting costs most, because the design is already fixed. |
