---
name: ba-verify-brief
description: Run the brief check and paste what it said. Use before a brief is approved, after any edit to it, or when someone asks whether it is ready.
---

# Verify the brief

A brief is ready when a check has run on it and the output is on the record. Reading it and feeling that it is fine is not a check: the failures that matter are the ones a reader skips, like a requirement with no criterion or an exclusion with no reason.

## Use when

- A brief is about to be sent for approval.
- Someone edited the brief after the last check.
- A reviewer asks whether the brief is ready, and the answer should be a command output.
- A change request altered a requirement and the brief was updated.

## Do not use when

- There is no brief yet. Write it first.
- The question is whether a requirement is the right one. No script answers that.

## What this skill does not do

It does not decide whether the requirement is correct, does not judge the design, does not estimate the work, and does not approve the brief. It runs the check, pastes the output, and reports the exit status.

## Step 1: Run the script

The script lives with this skill:

```
python3 scripts/verify_brief.py requirements/brief.md
```

It takes one file and prints every problem with its line number. Exit status 0 means no problems, 1 means at least one, 2 means the file could not be read.

## Step 2: Know what it checks

| Check | Rule |
|---|---|
| Header | `Version`, `Date`, `Decider` and `Status` are present; the version is a number; the status is draft or approved |
| Sections | The nine required sections exist and are not empty |
| Vague words | Words like quick, easy, robust, user friendly, optimal and good are refused, with the line |
| Requirements | Each line has an id `R-001`, a sentence of at least 25 characters, and a unique id |
| Criteria | Each line has an id `AC-001`, a `Given`, a `When` and a `Then`, at least one number, and a `Covers R-001` link |
| Coverage | Every requirement is covered by at least one criterion |
| Exclusions | Every out of scope line carries `(later)`, `(never)`, `(not ours)` or `(unknown` |
| Priority | Every priority line starts with must, should, could or won't |
| Questions | Every open question names an `owner:` |

The check is mechanical on purpose. It cannot tell whether a requirement is true; it can tell whether the brief says it in a form someone can test.

## Step 3: Fix the brief, not the script

When the script reports a problem, the fix belongs in the brief:

```markdown
FAIL [vague] line 10: 'quickly' cannot be tested; state the value
```

The fix is a number or a state: "within 2 seconds at 500 requests a second", or "before the clerk confirms". Editing the word list so the word passes is a decision about the standard, and it goes through the decider.

## Step 4: Record the run

```markdown
# Brief check, <date>

Command: python3 scripts/verify_brief.py requirements/brief.md
Exit status: 0
Output:
<pasted, unedited>
Brief version checked: 2
Checked by: <name>
```

The version line matters. A check of version 1 says nothing about version 2, and a brief that changed after the check is unverified.

## Step 5: Report it as it is

- Exit 0: the brief passes the mechanical check. It still needs the decider's approval.
- Exit 1: the brief is not ready. List the problems in the message, not the count alone.
- Exit 2: the file was not read. That is a path problem, not a passing brief.

Never describe a failed run as "mostly fine". A brief with one uncovered requirement is a brief with one requirement nobody can accept.

## Exit criteria

- The script was run on the current version of the brief.
- The output is pasted unedited, with its exit status.
- Every reported problem is either fixed in the brief or listed as open with an owner.
- The record names the brief version and the person who ran the check.
- The report to the decider says pass or fail, and nothing in between.
- No word was removed from the check's list without a recorded decision.

## Red flags

- A brief approved with no run on record.
- A pasted output that does not match the file, for example a clean run against a brief that still has a vague word.
- A check run on version 1 while version 2 is the one being approved.
- A problem list summarised as "a few small things".
- A word list edited to make a brief pass.
- The script changed after the run, with no new run.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "I read it carefully, it is fine" | Reading skips the mechanical failures, which are the ones that survive to the build. |
| "The script is only a formality" | The script found the uncovered requirement that the careful reader missed. That is the whole value. |
| "I will run it after the last edit" | The last edit is the one that breaks it. Run it on the version being approved. |
| "The output is long, I will summarise it" | A summary is how a fail becomes a maybe. Paste it and say the exit status. |
