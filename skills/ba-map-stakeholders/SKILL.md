---
name: ba-map-stakeholders
description: Find who decides, who is affected, who agrees. Use when a request has no named owner, when two people disagree, or before scope is fixed.
---

# Map the stakeholders

A requirement with no named decider is a rumour. The map answers three questions: who can approve this, who has to live with it, and who can stop it. It is short, it is dated, and it is the first artifact in every piece of work.

## Use when

- A request arrives as "the team wants" or "the client asked" with no name attached.
- Two people give different answers about the same thing.
- Scope is about to be fixed and nobody has checked who else is affected.
- A release affects people outside the team that builds it.

## Do not use when

- The decider is named, the affected group is named, and both are already recorded.
- The question is about the org chart rather than about this requirement.

## What this skill does not do

It does not decide who should have authority, does not run the meeting where authority is granted, and does not negotiate priorities between stakeholders. It records who holds each role, with evidence, and names the gaps.

## Step 1: Sort people into four roles

Each person gets one or more roles. A role with no name is a finding, not a blank to fill later.

| Role | Meaning | Evidence that it is true |
|---|---|---|
| Decider | Can say yes or no to this requirement | A written statement, a job title in a source you can cite, or a message |
| User | Works with the result | A named group, a count, and how they use it now |
| Affected | Feels the change without using it | A named group and the effect in one sentence |
| Blocker | Can stop the work without approving it | The rule or the approval they hold |

A person can be decider and user. A person who is only affected is not a decider, and asking them to approve slows the work and hides the real one.

## Step 2: Ask three questions of each name

1. **What do they get when this works?** If the answer is "nothing", they are affected, not a user.
2. **What do they lose?** Every change takes something: time, a familiar screen, a workaround. A change with no loss for anyone usually has no effect for anyone either.
3. **What will they do if it is wrong?** A person who can revert it or refuse to use it has more power than their title suggests.

Record the answers, not your impression of them.

## Step 3: Find the decider for each decision

Split the request into decisions, because different people usually own different ones:

| Decision | Decider | Basis | Date |
|---|---|---|---|
| Which cases get the new fee | A. Rahma, finance lead | owns the fee policy | 2026-12-22 |
| Whether the screen changes this release | B. Tan, product | owns the release plan | 2026-12-22 |
| Whether the data can leave the system | C. Wit, security | holds the data approval | not yet named |

A row whose basis is "they seem senior" is not a basis. Name the policy, the plan or the approval they hold.

## Step 4: Name the gaps

```markdown
## Gaps
- The fee policy has two owners in different documents. Ask which one is current before writing the rule.
- Nobody has been named for the customer support change. The support lead is affected and will hear about it from users.
```

A gap is written, not worked around. The brief cannot be approved while a decision it depends on has no owner.

## Step 5: Record the map

```markdown
# Stakeholders

Owner of this map: <name>
Last checked: <date>

| Name | Role | What they get | What they lose | Decision they hold |
|---|---|---|---|---|

## Gaps
## Who has been told, and when
```

The "who has been told" section matters: a decider who hears about the requirement at the review is a decider who says no at the review.

## Exit criteria

- Every decision the requirement depends on has a named decider or a written gap.
- Every user group has a name and a count, or a written note that the count is unknown.
- Each person's role is backed by a citation, a title or a message, not by seniority.
- The gaps are listed with the question that closes each one and who must answer.
- The map is dated, and its owner is named.
- Nothing in the map decides a solution.

## Red flags

- A requirement approved by a group, with no single name behind it.
- A stakeholder list that is only the people in the room.
- A decider named for a decision that belongs to someone else.
- Affected groups discovered after the build, when they cannot change anything.
- A map with no gaps: it usually means nobody looked for the person who disagrees.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "Everyone knows the product owner decides" | Then writing the name costs one line and removes the argument later. |
| "We will consult users after the design" | After the design, users can only object. Before it, they can tell you what the work is. |
| "The sponsor is too senior to bother" | The sponsor is exactly who approves it, and who is unavailable at the worst moment if nobody warned them. |
| "Two deciders is safer" | Two deciders is a decision that never closes. Name one, and name the escalation. |
