---
name: ba-prioritize-backlog
description: Order the backlog by a stated rule. Use when everything is urgent, when a deadline forces a cut, or when priority came from volume of voice.
---

# Prioritize the backlog

Priority is a decision, not a feeling and not a volume. Every item gets a rank, the rule that produced the rank, and the name of the person who agreed to it. A backlog ordered by whoever spoke last is a backlog that will be reordered next week.

## Use when

- Everything is marked urgent.
- A fixed date forces a cut and someone has to say what goes.
- An item is first because its requester is senior, loud, or in the room.
- Two items cannot both be built and nobody will choose.

## Do not use when

- The list has one item. Order it when there is a choice.
- The question is whether the item is worth building at all. That is scope.

## What this skill does not do

It does not decide what the business wants, does not set the budget, does not negotiate with stakeholders, and does not estimate effort. It applies an agreed rule to the list and records who agreed to the result.

## Step 1: Fix the constraint before ranking

Priority only means something inside a limit:

| Constraint | What it makes possible |
|---|---|
| A date | Ranking by what must be in by that date, and what can slip |
| A team size and a period | Ranking by capacity, which forces the cut |
| A budget | Ranking by cost, which exposes the items that cannot fit |

A backlog with no constraint cannot be prioritized, only reordered. Ask for the constraint first, and record it.

## Step 2: Choose one rule and write it down

Four rules that work. Pick one for the release, not one per item:

| Rule | Order by | Fits when |
|---|---|---|
| Must, should, could, will not | Obligation first, then value, then nicety, then refused | A fixed date and a contractual commitment |
| Cost of delay over effort | Highest value per unit of work first | A period with capacity and many candidates |
| Risk first | The item that removes the biggest unknown first | The requirement is still uncertain |
| Dependency order | The item others wait on first | The work has a chain that cannot be reordered |

Mixing rules in one list is how an item with a loud sponsor beats an item a release depends on.

## Step 3: Rank with a reason per line

```markdown
| Rank | Item | Rule result | Why it sits here | Agreed by | Date |
|---|---|---|---|---|---|
| 1 | S-014 fee shown before confirmation | must | the policy is live and the fee is charged by hand today | A. Rahma | 2026-12-22 |
| 2 | S-015 fee posted to ledger | must | month close fails without it | A. Rahma | 2026-12-22 |
| 3 | S-016 fee waived with reason | could | workaround exists and costs 20 minutes a week | A. Rahma | 2026-12-22 |
```

The "why it sits here" column is the part that survives the next argument.

## Step 4: Use must with a limit

When the rule is must, should, could, a must list that holds everything is not a priority. Apply the usual constraint: musts together should not fill the whole capacity, or the first slip takes the release with it.

Record the cut explicitly:

```markdown
Must: 60 percent of capacity
Should: 20 percent
Could: the rest, cut first when time runs short
Will not: listed in the scope, with reasons
```

## Step 5: Record what the order costs

Every rank pushes something down. Name it:

```markdown
## What this order delays
- S-016 waiver: the manual workaround continues, about 20 minutes a week.
- R-009 trial accounts: the question stays open and the fee may be wrong for that group.
```

A priority list with no cost is a list nobody had to choose on.

## Exit criteria

- The constraint is written: a date, a capacity, or a budget.
- One rule is chosen and named for the whole list.
- Every item has a rank, the rule result, a reason and the name of who agreed.
- Musts are bounded by a stated share of capacity, or the list says why not.
- What the order delays is written, with its cost.
- The list is dated and versioned, and reordering it requires a new version.
- Nothing in the ranking decides a design or a price.

## Red flags

- Every item marked must.
- A rank explained by who asked for it.
- A list reordered in a meeting with no record of the change.
- An item that has been rank one for three releases and never started.
- A priority list with no constraint behind it.
- Two rules in one list, so the comparison is not like for like.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "Everything is a must this quarter" | Then the constraint is missing, and the first slip decides the order for you. |
| "The sponsor wants it first" | The sponsor can decide. Write it as their decision, with a date, and show what it pushes down. |
| "We will reorder when we know more" | Reordering is fine. Reordering with no record is how the same argument returns every week. |
| "Ranking is the product owner's job" | The rule and the record are yours. The decision stays theirs. |
