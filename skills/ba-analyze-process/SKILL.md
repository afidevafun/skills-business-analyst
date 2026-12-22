---
name: ba-analyze-process
description: Turn a process into rules and a decision table. Use when a step hides a policy, when two paths conflict, or before automating work.
---

# Analyze the process

A process is a set of rules that people apply, sometimes by memory. This skill pulls the rules out of the steps, writes them where they can be checked, and uses a decision table so every case has an answer. A process whose rules live in one person's head is a process with a single point of failure.

## Use when

- A step says "check the policy" and the policy is not written.
- Two people apply the same step differently and both are sure they are right.
- A process is about to be automated, and the exceptions are still verbal.
- A decision table would settle an argument faster than another meeting.

## Do not use when

- The process is not modelled yet. Model the current state first.
- The question is which tool should run it. That is a solution decision.

## What this skill does not do

It does not redesign the process, does not choose or configure a tool, does not decide the policy, and does not judge whether the process is efficient. It makes the rules explicit and testable, and names the ones nobody owns.

## Step 1: Mark every decision in the process

Read the current state model and mark each step where someone chooses:

```markdown
| Step | The choice | Who makes it | Where the rule lives |
|---|---|---|---|
| 4 | apply the late fee or not | finance clerk | a note on the wall |
| 7 | escalate to a manager | support agent | memory, "over 500" |
```

A choice with no written rule is a finding. A choice with two written rules is a bigger one.

## Step 2: Write each rule in one sentence

```markdown
R-004: A late fee of 2 percent applies when the payment arrives more than 10 days after the due date.
R-005: No fee applies when the customer is on the approved payment plan.
```

A rule that needs "and" twice is two rules. A rule that names a person as the condition ("when the manager says so") is a rule that has not been written yet.

## Step 3: Build the decision table

One table per decision. Conditions as rows, cases as columns, and one outcome per column:

```markdown
| Condition | C1 | C2 | C3 | C4 |
|---|---|---|---|---|
| Payment more than 10 days late | yes | yes | no | yes |
| On an approved payment plan | no | yes | no | no |
| Amount under 50.00 | no | no | - | yes |
| **Outcome** | fee 2 percent | no fee | no fee | fee 1 percent |
```

Rules for a table that works:

- **Every column has exactly one outcome.** A column with two is a rule nobody decided.
- **No column contradicts another.** Two identical condition columns with different outcomes is the bug the table exists to find.
- **Every condition combination that can happen is a column.** Use "-" only where the condition genuinely does not matter, and say why.
- **The table is finite.** If the conditions produce more columns than a page, the decision needs to be split.

## Step 4: Find the gaps and the overlaps

Walk the table and record three kinds of finding:

| Finding | Meaning | What to do |
|---|---|---|
| Gap | A case that can happen has no column | Write the question for the rule owner |
| Overlap | Two columns cover the same case | Ask which rule wins |
| Orphan | A written rule with no column | Either the table is wrong or the rule is dead |

```markdown
## Findings
- Gap: a customer on a payment plan who is also more than 10 days late. C2 covers it, C1 nearly does. Ask the policy owner which applies.
- Orphan: R-009 (waiver over 100.00) is in the policy but not in the table. Nobody has applied it in a year.
```

## Step 5: Publish the rules with the process

```markdown
# Process, <name>

Owner: <name>
Version: <n>, <date>
Rules: R-004 to R-009
Decision table: late fee, 4 cases
## Rules
## Table
## Findings, with the owner of each question
## What this does not decide
```

The last section matters: the table says what the rule is, not who should approve an exception, and not how the software should implement it.

## Exit criteria

- Every decision step in the process is listed, with who makes it and where the rule lives.
- Every rule is one sentence, numbered, and owned.
- Every decision has a table with one outcome per column and no contradictions.
- Gaps, overlaps and orphans are listed with the question and its owner.
- The table has been read against the current state model, and every real case has a column.
- Nothing in the analysis picks a tool, a design or an efficiency target.

## Red flags

- A rule whose condition is a person's name.
- A table column with two outcomes.
- Two rules that give different answers for the same case, both still in force.
- A table with fewer cases than the process has exceptions.
- An exception handled by asking someone, with no rule recorded.
- A rule that changed after the table was written, with no new version.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The rule is obvious to everyone doing the work" | Obvious rules are applied differently by different people, and the table is how you find out. |
| "The exception is too rare to write down" | Rare exceptions are exactly the cases the table must not miss, because nobody remembers them. |
| "The table is too technical for the business" | The table is the business rule. The software is the technical part. |
| "We will write the rules when we automate" | Automating an unwritten rule bakes in one person's reading of it. |
