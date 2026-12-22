---
name: ba-route-work
description: Send a requirement request to the right skill. Use when work arrives, when two skills could fit, or when a brief must ship with evidence.
---

# Route requirement work

A request arrives as a sentence: build this, change that, the report is wrong. Before anything is written, decide which skill owns it and what the output proves. One request, one skill, one artifact, one piece of evidence.

## Use when

- A request for requirement work arrives and no artifact exists yet.
- Two skills could plausibly fit and the choice changes what gets produced.
- A brief is about to be approved and you need to know what evidence it must carry.

## Do not use when

- The request is a decision that belongs to the product owner or the sponsor. Route it back with the question that settles it.
- The request is a task for engineering, design or testing. Say so and stop.

## The role boundary

A business analyst owns the requirement: what is being built, for whom, how far the scope reaches, what counts as done, in what order, and what happens when it changes. This skill does not design a solution, does not decide architecture, does not write code, does not judge technical quality and does not set a price. Every skill in this set carries the same boundary.

## Step 1: Read the request for three things

| Question | Why it decides the route |
|---|---|
| Who wants this, and who can say no? | No named owner means no requirement. Start with stakeholders. |
| What changes for that person when it works? | No observable change means the ask is a solution, not a need. Start with elicitation. |
| How would anyone know it is done? | No test means no acceptance criteria, whatever else exists. |

If any of the three is missing, the first skill is the one that fills it.

## Step 2: Match it to one skill

| The request sounds like | Skill | Artifact | Evidence |
|---|---|---|---|
| "Build this" with no named owner | `ba-map-stakeholders` | `requirements/stakeholders.md` | Every decision has a named person and a date |
| "Make it better" with no need behind it | `ba-elicit-requirement` | `requirements/elicit/<date>-<topic>.md` | The need in the requester's own words, plus the ask they arrived with |
| "How does it work today?" | `ba-model-current-state` | `requirements/current-state.md` | Every step names who does it and what happens on exception |
| "Is this in scope?" | `ba-define-scope` | `requirements/scope.md` | In, out and deferred, each with a reason and an owner |
| "When is it done?" | `ba-write-acceptance` | `requirements/acceptance.md` | Each criterion can pass or fail on a stated check |
| "Write the story" | `ba-write-user-story` | `requirements/stories.md` | Each story names a user, a value and a way to size it |
| "What first?" | `ba-prioritize-backlog` | `requirements/priority.md` | Each item has a rank, the rule that produced it and who agreed |
| "The process is a mess" | `ba-analyze-process` | `requirements/process/<process>.md` | Rules and exceptions in a table, no missing branch |
| "What data do we need?" | `ba-spec-data` | `requirements/data.md` | Each field has a type, a rule, a source and an owner |
| "The client changed their mind" | `ba-manage-change` | `requirements/changes/<id>.md` | Impact, decision, decider and date |
| "Write it up" | `ba-write-brief` | `requirements/brief.md` | The brief passes the check |
| "Is every requirement covered?" | `ba-check-traceability` | `requirements/traceability.md` | Every requirement has a criterion and a proof |
| "Is the brief ready?" | `ba-verify-brief` | `requirements/verify/brief.txt` | The script output, pasted, with its exit status |

## Step 3: Name the artifact and the evidence before starting

Write both down in `requirements/index.md`:

```markdown
| Request | Skill | Artifact | Evidence | State |
|---|---|---|---|---|
| A-14 late fee rule | ba-analyze-process | requirements/process/late-fee.md | decision table has a row per case | open |
```

A row with no evidence column filled is not started, it is hoped for.

## Step 4: Order the work when more than one skill is needed

The usual order, and the reason for it:

1. **Stakeholders**, because a requirement with no decider cannot be approved.
2. **Elicitation**, because the ask is rarely the need.
3. **Current state**, because a change to a process you have not modelled is a guess.
4. **Scope**, because writing detail before the boundary moves the boundary later.
5. **Acceptance and stories**, because a requirement without a test is a wish.
6. **Priority**, because ordering changes what gets written in detail.
7. **Brief**, because it is the summary, and a summary of nothing is nothing.
8. **Traceability and the check**, because they are how the rest is believed.

Two skills in the same step are allowed when they share an input, for example stories and acceptance criteria from the same interview.

## Step 5: Close the route

The work item is closed when:

- The artifact exists at the path in the table.
- The evidence column names something a second person can inspect.
- The brief, if one exists, still matches the artifact.

## Exit criteria

- One skill is named for the request, and the reason it beat the alternatives is written down.
- The artifact path and the evidence are recorded in `requirements/index.md` before the work starts.
- Any missing input that changed the route is named, with the person who must supply it.
- The boundary was applied: no solution, no architecture, no code, no price.
- When the work closed, the artifact, the evidence and the brief agree.

## Red flags

- A request routed to a writing skill before the owner is named.
- A brief that exists while its source artifacts do not.
- Two skills named for one request with no order between them.
- An evidence column filled with "reviewed" or "agreed" and no name or date.
- A route chosen because that skill is the one you like writing.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The request is clear, skip to the brief" | Clear to you is not agreed by the decider. The brief would record your reading as if it were theirs. |
| "We can fix the scope later" | Later is after someone has built to the old boundary. That is the change request you were avoiding. |
| "The owner will appear once we show something" | Then the something has no owner and no approval, and the demo decides the requirement. |
| "Evidence is bureaucracy" | Evidence is how the next person knows the brief was checked rather than typed. |
