# The check, run on a real brief

This record shows the script working on the two example briefs in this folder. The outputs are pasted from the runs, not written from memory.

Script: `scripts/verify_brief.py`
Python: 3.11
Run from the `skills/ba-verify-brief` directory.

## The failing brief

`references/example-failing.md` is a brief that looks finished. It has requirements, criteria and questions. It is missing two sections, it states the purpose with words nobody can test, three exclusions carry no reason, and one requirement has no criterion.

```
$ python3 scripts/verify_brief.py references/example-failing.md
brief: references/example-failing.md
sections: 8  requirements: 4  criteria: 4
  FAIL [section] file: missing section: ## Priority
  FAIL [section] file: missing section: ## Risks
  FAIL [vague] line 10: 'quickly' cannot be tested; state the value
  FAIL [vague] line 10: 'easy' cannot be tested; state the value
  FAIL [vague] line 10: 'robust' cannot be tested; state the value
  FAIL [coverage] line 32: R-002 has no acceptance criterion
  FAIL [scope] line 19: out of scope line has no reason: (later), (never), (not ours) or (unknown
  FAIL [scope] line 20: out of scope line has no reason: (later), (never), (not ours) or (unknown
  FAIL [scope] line 21: out of scope line has no reason: (later), (never), (not ours) or (unknown
9 problem(s). This brief is not ready.
$ echo $?
1
```

Nine problems, exit status 1. The script refuses the brief, which is the point: a person reading it would have called it nearly ready.

## The passing brief

`references/example-passing.md` is the same brief after the work: both sections added, the purpose rewritten with values, each exclusion given a reason, R-002 given a criterion, and a priority list with the four words.

```
$ python3 scripts/verify_brief.py references/example-passing.md
brief: references/example-passing.md
sections: 10  requirements: 4  criteria: 4
  ok: every requirement has a criterion, every criterion has a value and a link
0 problems. This brief passes.
$ echo $?
0
```

## Every rule fires

A check that has never failed is a check nobody can trust. Each rule was probed with a throwaway brief built to break it, and each one reported its problem:

```
$ python3 scripts/verify_brief.py /tmp/probe.md
brief: /tmp/probe.md
sections: 9  requirements: 1  criteria: 2
  FAIL [header] file: status must be draft or approved, found 'maybe'
  FAIL [header] file: decider is empty or a placeholder
  FAIL [header] file: version must be a number, found 'one'
  FAIL [requirement] line 17: R-001 is not a sentence; end it with a period
  FAIL [requirement] line 18: duplicate id R-001
  FAIL [criterion] line 20: AC-001 has no 'given' part; use given, when, then
  FAIL [criterion] line 20: AC-001 has no 'when' part; use given, when, then
  FAIL [criterion] line 20: AC-001 has no 'then' part; use given, when, then
  FAIL [criterion] line 20: AC-001 covers no requirement; add 'Covers R-001.'
  FAIL [criterion] line 20: AC-001 states no value; a criterion without a value cannot fail
  FAIL [criterion] line 21: AC-002 covers R-009, which is not in the brief
  FAIL [coverage] line 18: R-001 has no acceptance criterion
  FAIL [priority] line 23: priority line must start with must, should, could or won't
  FAIL [question] line 27: open question has no owner; add 'owner: <name>'
14 problem(s). This brief is not ready.
$ echo $?
1
```

## What the check cannot do

- It cannot tell whether a requirement is the right one, or whether the value in a criterion is correct. Those are the decider's work.
- It cannot see a requirement that nobody wrote down.
- It reads the words, so a requirement that is vague in a way its word list does not hold will pass. The list is in the script, so it can be extended, and extending it is a decision worth recording.
- It says nothing about the design, the estimate or the code, by design.

## What it is for

The check is the last step before a brief is approved. It does not replace reading the brief. It makes the reading shorter, because the mechanical failures are already listed.
