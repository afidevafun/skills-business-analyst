# Brief: Late fee on invoices

- Version: 2
- Date: 2026-12-22
- Decider: A. Rahma, finance lead
- Status: approved

## Purpose

Charge the late payment fee without a manual entry, and show the fee to the clerk before it is applied, so no customer is charged without warning.

## Scope

- Invoices above 500.00.
- The fee shown on the confirmation screen before the clerk confirms.
- A fee of 2 percent of the invoice total, capped at 100.00.

## Out of scope

- Fee waivers for long-standing customers (later, after the release).
- Trial accounts (unknown: the policy lead answers by 2026-12-29).
- The ledger posting itself (not ours: the finance system posts it).

## Stakeholders

- A. Rahma, finance lead, decides the fee policy and approved this version.
- Six finance clerks apply the fee by hand today, about 40 minutes a week.
- Customer support hears from the customer when a fee is unexpected.

## Requirements

- R-001: A late fee of 2 percent applies when payment arrives more than 10 days after the due date.
- R-002: The fee is shown on the confirmation screen before the clerk confirms the invoice.
- R-003: The fee is never more than 100.00 on one invoice.
- R-004: A customer on an approved payment plan is charged a fee of 0.00.

## Acceptance criteria

- AC-001: Given a confirmed invoice of 100.00 that is 12 days late, when the payment arrives, then the invoice shows a fee of 2.00. Covers R-001.
- AC-002: Given a confirmed invoice of 100.00 that is 10 days late, when the payment arrives, then the invoice shows a fee of 0.00. Covers R-001.
- AC-003: Given an invoice of 6000.00 that is 30 days late, when the clerk opens the confirmation screen, then the screen shows a fee of 100.00. Covers R-002, R-003.
- AC-004: Given a customer on an approved payment plan, when the payment arrives 20 days late, then the invoice shows a fee of 0.00 and the plan reference. Covers R-004.

## Priority

- Must: R-001 and R-002, because the policy is live and the fee is applied by hand today.
- Should: R-003, because the cap is enforced by the clerk checking a note.
- Could: R-004, because the workaround costs about 20 minutes a week.
- Won't: the waiver above 100.00, refused by the finance lead on 2026-12-22.

## Risks

- The due date comes from two systems that disagree. If the wrong one wins, the fee is applied to the wrong invoices.
- Trial accounts are undecided. If they are charged, the support queue takes the calls.

## Open questions

- Do trial accounts carry the fee? owner: A. Rahma
- Which system is the source of truth for the due date? owner: finance systems lead

## What this brief does not decide

The screen layout, the ledger format, the customer message wording, and how the fee is calculated in code.
