# Brief: Late fee on invoices

- Version: 1
- Date: 2026-12-20
- Decider: A. Rahma, finance lead
- Status: draft

## Purpose

Charge the late payment fee quickly, with an easy screen for the clerks, and make the fee robust for trial accounts.

## Scope

- Invoices above 500.00.
- The fee shown on the confirmation screen.

## Out of scope

- Fee waivers for long-standing customers.
- Trial accounts.
- The ledger posting itself.

## Stakeholders

- A. Rahma, finance lead, decides the fee policy.
- Six finance clerks apply the fee by hand today.
- Customer support hears about it first when the fee surprises a customer.

## Requirements

- R-001: A late fee of 2 percent applies when payment arrives more than 10 days after the due date.
- R-002: The fee is shown on the confirmation screen before the clerk confirms.
- R-003: The fee is never more than 100.00 on one invoice.
- R-004: A customer on an approved payment plan is charged no fee.

## Acceptance criteria

- AC-001: Given a confirmed invoice of 100.00 that is 12 days late, when the payment arrives, then the invoice shows a fee of 2.00. Covers R-001.
- AC-002: Given an invoice of 100.00 that is 10 days late, when the payment arrives, then no fee is added. Covers R-001.
- AC-003: Given an invoice of 6000.00 that is 30 days late, when the payment arrives, then the fee is 100.00 and not 120.00. Covers R-003.
- AC-004: Given a customer on an approved payment plan, when the payment arrives late, then the invoice shows a fee of 0.00 and the plan reference. Covers R-004.

## Open questions

- Does the fee show for trial accounts? owner: A. Rahma
- Which system is the source of truth for the due date? owner: finance systems lead

## What this brief does not decide

The screen layout, the ledger format and the wording of the customer message.
