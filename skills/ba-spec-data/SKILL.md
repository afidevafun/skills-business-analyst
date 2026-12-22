---
name: ba-spec-data
description: Name the data a requirement needs. Use when a field has no rule, when reports disagree, or before a storage design is chosen.
---

# Specify the data

A requirement that needs data says which data, in what form, with what rule and who owns it. This skill writes that down without choosing a database, a table or a format. The point is that two people reading the spec would accept and reject the same record.

## Use when

- A requirement mentions a customer, an order or an amount with no definition.
- Two reports show different numbers for the same thing.
- A field exists and nobody knows what values are allowed.
- Data is about to be stored, migrated or shared with another system.

## Do not use when

- The question is which database, index or schema to use. That is a technical design decision.
- The data is already specified, owned and validated, and the question is about a new consumer.

## What this skill does not do

It does not design the storage, does not choose a format, does not write migration code, does not decide retention law, and does not approve a data sharing agreement. It records what the requirement needs, with rules and owners, and names the questions that belong to someone else.

## Step 1: List the entities the requirement names

An entity is a thing the business talks about: customer, order, invoice, fee, payment plan. For each one:

```markdown
| Entity | What one instance is | Who creates it | Who owns it |
|---|---|---|---|
| Invoice | one bill for one order | billing | finance |
```

An entity with no owner is a table nobody will fix when it is wrong.

## Step 2: Give every field five facts

| Fact | Example | Why it matters |
|---|---|---|
| Name | `late_fee_amount` | Two names for one field is two fields |
| Meaning | the fee charged on this invoice, in the invoice currency | Ambiguity here is a wrong number |
| Type and shape | decimal, 2 places, 0.00 to 100000.00 | The range is a rule, not a technical detail |
| Required | always, or only when the invoice is late | "Optional" hides a condition |
| Source | calculated from the payment date and the policy | Where the value comes from decides who can change it |

A field with no meaning line will be used for something else within a year.

## Step 3: Write the validation rules as business rules

```markdown
V-003: The fee is 2 percent of the invoice total when the payment is more than 10 days late.
V-004: The fee is never more than 100.00.
V-005: The fee is 0.00 when the customer is on an approved payment plan.
```

Each rule needs an id so a criterion can point at it, and an owner so a change has somewhere to go.

## Step 4: Separate what must be true from what must be shown

Two lists, because they fail differently:

- **Integrity**: what the data must satisfy to be correct, whoever writes it. A fee that exceeds the cap is wrong even if nobody looks.
- **Presentation**: how it is shown, rounded and labelled. Two decimals on screen, a currency symbol, a label in the reader's language.

A rule put in the wrong list is either enforced where it cannot be, or shown where it cannot be trusted.

## Step 5: Record the gaps that belong to someone else

```markdown
## Not decided here
- How long fee records are kept. Owner: legal. Question sent 2026-12-22.
- Whether the fee is exposed through the public interface. Owner: product.
- Which system is the source of truth for the payment date. Owner: finance systems.
```

Each of those is a real requirement input, and each one blocks a different part of the work. Naming them keeps them from being decided by whoever writes the code first.

## Exit criteria

- Every entity the requirement names is listed, with an owner.
- Every field has a name, a meaning, a type and shape, a required condition and a source.
- Every validation rule is numbered, in one sentence, with an owner.
- Integrity rules and presentation rules are in separate lists.
- Every gap has a named owner and a recorded question.
- No storage, format, index or tool is chosen anywhere in the spec.
- The spec is dated and versioned.

## Red flags

- A field called "status" with no list of values.
- A field with no owner.
- A rule enforced only in a screen, so another path around it exists.
- Two systems both claiming to be the source of truth.
- A retention or privacy question answered by an engineer.
- A spec that describes tables instead of business concepts.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The database schema is the spec" | The schema is one implementation of it, and it will change while the rule does not. |
| "Validation is a technical concern" | The cap and the condition are policy. The code only enforces what someone decided. |
| "We will define the field when we build it" | Then the first person to build it defines it, and the second person disagrees. |
| "Legal will tell us later" | Later is after the data exists. Ask now, in writing, with a date. |
