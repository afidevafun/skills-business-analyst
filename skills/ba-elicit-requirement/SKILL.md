---
name: ba-elicit-requirement
description: Get the real requirement out of a person. Use when a request is one sentence, when the ask is a solution, or when nobody has asked why.
---

# Elicit the requirement

People bring solutions, not requirements. The job is to find the work behind the ask, in their words, and write it down before it turns into a design nobody questioned.

## Use when

- The request is a sentence with no reason attached.
- The ask names a screen, a field or a button, which is a design decision made early.
- Nobody has asked what happens today when the thing fails.
- Two people describe the same need differently.

## Do not use when

- The requirement is already written, agreed and owned, and the question is only about wording.
- The person wants a decision you are not allowed to make. Send it to the decider.

## What this skill does not do

It does not propose a solution, does not choose a design, does not promise a date, and does not decide whether the request is worth building. It records what the person needs, what they do today, and what would count as solved.

## Step 1: Ask about the work, not the software

Six questions, in this order. Each one has a purpose beyond politeness.

| Question | What it gets you |
|---|---|
| "Walk me through what you do now, step by step" | The current state, including the workarounds nobody documented |
| "Where does it go wrong?" | The exception, which is usually the real requirement |
| "What do you do when it goes wrong?" | The cost of the failure, in time or money |
| "Who else is involved?" | The stakeholders, and the handoffs that fail |
| "How would you know it was fixed?" | The observable result, in the person's own measure |
| "What would you not want changed?" | The constraint nobody mentions until it breaks |

Ask one at a time. A list of questions sent in a message gets a summary of answers; a conversation gets the exception.

## Step 2: Separate the need from the ask

Every elicitation note keeps two columns, because they are not the same thing:

```markdown
| What they asked for | What the work needs |
|---|---|
| A button to resend the invoice | Invoices fail silently today; the sender learns about it from the customer |
| A field for the customer number | Two customers share a name; the number is the only reliable match |
```

If the need column stays empty, the conversation has not happened yet, whatever the meeting notes say.

## Step 3: Write what they said, then what you understood

Two records, kept apart:

- **Verbatim**: the sentence that carries the requirement, quoted with the speaker and the date.
- **Reading**: your restatement, marked as your reading.

```markdown
## Verbatim
> "By the time we find out, the customer has already called twice." (A. Rahma, 2026-12-22)

## Reading
The invoice send fails without a visible error. The requirement is a signal to the sender, not a resend button.
```

A reading presented as a quote is the most expensive kind of error: it survives every review because everyone believes the person said it.

## Step 4: Test the requirement for the five failures

| Failure | Question that exposes it |
|---|---|
| It is a solution | "What would you do if we could not build that?" |
| It is two requirements | "If we did only the first half, would that help?" |
| It is unmeasurable | "How many, how often, how fast?" |
| It contradicts an existing rule | "Who owns the rule this replaces?" |
| It has no owner | "Who says yes to this?" |

Each failure is recorded next to the requirement, not smoothed over in the retelling.

## Step 5: Close the session

```markdown
# Elicitation, <topic>, <date>

Attendees:
Source of the request:
## Verbatim
## Reading
## Current work, step by step
## Exceptions and their cost
## What would count as solved
## Open questions, with an owner
## Next step, and who agreed to it
```

The open questions go to the stakeholders map if they are decisions, and to the person who can answer if they are facts.

## Exit criteria

- At least one verbatim quote carries the requirement, with a speaker and a date.
- The need column is filled for every ask.
- The current work is described step by step, including the workaround.
- The exception and its cost are written, or the note says there is none and why.
- Every open question has an owner, or it is listed as a gap.
- Your restatement is marked as a reading, never as a quote.
- Nothing in the note proposes a solution.

## Red flags

- A requirement that arrived fully formed as a screen design.
- A note with no verbatim quote.
- "They want it fast" recorded as a requirement instead of a question.
- An exception nobody described, in a process that must have one.
- A session with the requester only, when the work crosses three teams.
- Your summary presented as their words.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "They told me exactly what to build, so the requirement is clear" | They told you their guess at a solution. The requirement is what the guess was for. |
| "The exception is rare, skip it" | Rare exceptions are where the cost hides, and where the requirement usually lives. |
| "I know this process already" | You know the documented one. The workaround is the part that decides what to build. |
| "Asking why sounds confrontational" | Asking what happens today is not confrontation. Building the wrong thing is. |
