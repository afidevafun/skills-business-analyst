---
name: ba-check-traceability
description: Link every requirement to a criterion and a proof. Use when a release claims to be complete, when a requirement has no test, or before a brief is signed.
---

# Check traceability

Traceability answers one question: for each requirement, where is the test that proves it, and what did that test say? If a requirement has no criterion, nobody knows when it is done. If a criterion has no requirement, somebody built something nobody asked for.

## Use when

- A release is claimed complete and someone wants to know what that means.
- A requirement has no acceptance criterion.
- A criterion was written that no requirement supports.
- A brief is about to be approved, and the trace is the evidence behind it.

## Do not use when

- The requirement set is not written yet. Write the requirements first.
- The question is whether the tests pass. That is a test report, and it comes from whoever ran them.

## What this skill does not do

It does not run the tests, does not judge technical quality, does not fix the requirement, and does not decide whether a release ships. It builds the table that shows what is covered, what is missing and what is extra.

## Step 1: Build the table from the requirements

One row per requirement, and nothing else in the row but links:

```markdown
| Requirement | Version | Criterion | Criterion state | Proof | Owner |
|---|---|---|---|---|---|
| R-004 late fee | 2 | AC-012, AC-013 | written | verify/AC-012.txt | finance lead |
| R-005 payment plan exemption | 1 | none | missing | none | policy lead |
| R-009 waiver over 100.00 | 1 | AC-030 | written, stale | verify/AC-030.txt, dated 2026-11-02 | finance lead |
```

The proof column holds a path or an id, not the word "tested".

## Step 2: Walk it in both directions

Two passes, and both are needed:

- **Forward**: every requirement reaches at least one criterion, and every criterion reaches a proof.
- **Backward**: every criterion and every proof points back to a requirement that is still in scope.

A backward pass finds the work that got built because it was easy, and the criterion that was written to match what the build already did.

## Step 3: Mark the four failure states

| State | Meaning | Consequence |
|---|---|---|
| Missing | Requirement with no criterion | It cannot be accepted or refused, only discussed |
| Stale | Criterion whose proof predates the current requirement version | The proof does not cover what was agreed |
| Orphan | Criterion with no requirement | Something is being built that nobody asked for, or a requirement was deleted and the work was not |
| Unproven | Criterion with no proof | The criterion is a claim, not a check |

Every row in one of those states is a finding with an owner. A table with no findings is a table nobody filled honestly.

## Step 4: Check the version, not just the link

A link to a criterion is not enough when the requirement changed after the proof was recorded:

```markdown
R-004 v2 was approved on 2026-12-22 (C-003).
AC-012 was proven on 2026-12-19.
The proof is older than the version it is meant to cover.
```

A stale proof is worse than a missing one, because it looks like evidence.

## Step 5: Report coverage in one line, then the findings

```markdown
Coverage: 18 of 21 requirements have a current proof. 2 missing, 1 stale. 3 orphans.

## Findings
- R-005: no criterion. Owner: policy lead. Question: does the plan exempt the fee entirely, or defer it?
- R-009: proof dated 2026-11-02, requirement changed 2026-12-22. Owner: finance lead. Needs a rerun.
- AC-031: no requirement. Built with S-014. Either add the requirement or remove the criterion.
```

The coverage line is what a decider reads. The findings are what the work needs.

## Exit criteria

- Every requirement has a row, with its version.
- Every row shows a criterion state and a proof state, or names the gap.
- Both passes were done: forward from requirements, backward from criteria.
- Every failure state is listed with an owner and the question or action that closes it.
- Proofs older than the requirement version are marked stale, with both dates.
- The coverage line is present and counted, not estimated.
- The table is dated, and it names the version of the brief it belongs to.

## Red flags

- A proof column that says "tested" or "checked".
- A requirement set with no criteria at all, and a release still called complete.
- Criteria added after the build to match it.
- A coverage number with no list behind it.
- A requirement version that changed while its proof did not.
- Traceability kept in one person's spreadsheet, outside the repository.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The team says it is done" | Then the table says which requirement they mean, and which one they forgot. |
| "Criteria come after the build" | Then they describe the build, and the requirement was never tested. |
| "One requirement has no test, it is obvious" | Obvious requirements are the ones that quietly change behaviour and nobody notices. |
| "Traceability is overhead on a small release" | The table is one row per requirement, and it is what the approval rests on. |
