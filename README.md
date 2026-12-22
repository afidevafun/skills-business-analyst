# skills-business-analyst

14 agent skills for the Business Analyst role: own the requirement, and prove it is testable before anyone builds. Each skill is a directory under `skills/` holding a `SKILL.md`, and each one ends at an artifact under `requirements/` plus the evidence that closes it.

The role boundary is the same in every skill. A business analyst owns what is being built, for whom, how far the scope reaches, what counts as done, in what order, and what happens when it changes. A business analyst does not design the architecture, does not write code, does not judge technical quality, and does not set a price.

Three rules run through all of them:

- **A requirement is testable or it is not a requirement.** It has an id, a sentence and at least one criterion that can pass or fail on a stated check.
- **The decider is a name, not a group.** Every requirement has someone who can say yes or no, recorded with a date.
- **Nothing is invented to fill a gap.** If a rule, a value or an owner is unknown, the artifact says so, names the question, and names who answers it.

## Skills

**Foundation**

- `ba-route-work`: send a requirement request to the right skill, with its artifact and its evidence.
- `ba-map-stakeholders`: find who decides, who is affected and who can block, with a basis for each.
- `ba-elicit-requirement`: get the need behind the ask, in the person's own words.
- `ba-model-current-state`: write the process as it runs today, exceptions included.
- `ba-define-scope`: fix what is in, out and deferred, with a reason per line.

**Specification**

- `ba-write-acceptance`: criteria that pass or fail, never a mood.
- `ba-write-user-story`: a story a team can size, cut along the outcome.
- `ba-analyze-process`: rules and a decision table, so every case has an answer.
- `ba-spec-data`: the entities, fields, validation rules and owners a requirement needs.

**Control**

- `ba-prioritize-backlog`: order the list by one stated rule inside a stated constraint.
- `ba-manage-change`: what changed, what it costs, who decided, and the new version.
- `ba-write-brief`: the one document a team builds from and a decider approves.

**Proving**

- `ba-check-traceability`: every requirement to a criterion to a proof, in both directions.
- `ba-verify-brief`: run the brief check and paste what it said.

## Install

```
npx skills add afidevafun/skills-business-analyst --skill '*' -g -a claude-code -a pi -a hermes-agent -y
```

Drop `-g` to install into the current project instead of the user's home. Add `--list` to see the contents without installing anything.

Every skill registers as a command named after its directory: `/ba-verify-brief` in Claude Code and Hermes, `/skill:ba-verify-brief` in pi.

## What the skills produce

```
requirements/
  index.md                  every request with its skill, artifact and evidence
  stakeholders.md           who decides, who is affected, who can block
  elicit/<date>-<topic>.md  the session: verbatim quotes, reading, current work
  current-state.md          the process as it runs, with exceptions and costs
  scope.md                  in, out, deferred, with a reason per line
  stories.md                stories with their criteria and exclusions
  acceptance.md             criteria in given, when, then, with values
  priority.md               the rank, the rule and who agreed
  process/<process>.md      rules and the decision table
  data.md                   entities, fields, rules, owners
  changes/<id>.md           one change: before, after, impact, decision
  brief.md                  the brief the team works from
  traceability.md           requirement, criterion, proof, state
  verify/brief.txt          the check output, pasted with its exit status
```

## The brief check

`skills/ba-verify-brief/scripts/verify_brief.py` reads one brief and reports every problem with its line number. It checks the header fields, the nine required sections, a list of vague words, requirement ids and sentence form, criteria with `Given`, `When`, `Then` and a value, the `Covers R-001` link, coverage in both directions, a reason on every exclusion, one of four priority words, and an owner on every open question.

Exit status 0 means the brief passes, 1 means it does not, 2 means the file was not read.

`skills/ba-verify-brief/references/` holds the proof that the check works:

- `example-failing.md`: a brief that looks finished, with 9 problems reported and exit status 1.
- `example-passing.md`: the same brief after the work, with 0 problems and exit status 0.
- `example-checked.md`: both runs pasted, plus a probe brief that trips every rule in the script, because a check that has never failed cannot be trusted.

Run it yourself:

```
python3 skills/ba-verify-brief/scripts/verify_brief.py skills/ba-verify-brief/references/example-passing.md
```

## Sources

Ideas and conventions adapted from these sources. No text from any of them is copied into this repository. Each licence was read from the page itself, and every link below was opened before it was written here.

| Source | Link | Licence |
|---|---|---|
| A Guide to the Business Analysis Body of Knowledge (IIBA) | https://www.iiba.org/knowledgehub/business-analysis-body-of-knowledge-babok-guide/ | Copyright 2026 International Institute of Business Analysis, no open licence; ideas only |
| ISO/IEC/IEEE 29148:2018 | https://www.iso.org/standard/72089.html | Copyright ISO, a paid standard; ideas only |
| INVEST in Good Stories, and SMART Tasks (Bill Wake) | https://xp123.com/invest-in-good-stories-and-smart-tasks/ | Copyright 2026 XP123, all rights reserved; ideas only |
| Gherkin reference (Given, When, Then) | https://cucumber.io/docs/gherkin/reference/ | Copyright 2014-2026 The Cucumber Open Source Project; ideas only |
| What is MoSCoW Prioritization (Agile Business Consortium) | https://www.agilebusiness.org/resource/what-is-moscow-prioritization/ | Copyright 2026 Agile Business Consortium Limited; ideas only |
| Business Process Model and Notation, version 2.0 (OMG) | https://www.omg.org/spec/BPMN/2.0/ | An OMG specification, no open licence stated on the page read; ideas only |
| The New User Story Backlog is a Map (Jeff Patton) | https://jpattonassociates.com/the-new-backlog/ | Copyright Jeff Patton and Associates, no open licence stated; ideas only |

What each one contributed:

- **BABOK**: the idea that requirements and designs are different things, the stakeholder roles, and the requirement classification that separates business, stakeholder, solution and transition needs. It shapes `ba-map-stakeholders` and `ba-elicit-requirement`.
- **ISO/IEC/IEEE 29148**: the properties a requirement must have to be reviewable, and the idea that a requirement set is checked as a set, not line by line. It shapes `ba-write-acceptance` and `ba-check-traceability`.
- **INVEST**: the six checks a story must pass, used directly in `ba-write-user-story`.
- **Given, When, Then**: the criterion shape, used in `ba-write-acceptance` and checked by the script.
- **MoSCoW**: the four priority words and the rule that the must list is bounded, used in `ba-prioritize-backlog` and checked by the script.
- **BPMN**: the idea of a notation with an explicit start, end and decision, which shapes the tables in `ba-model-current-state` and `ba-analyze-process`. No notation file or diagram from the specification is included.
- **User story mapping**: the idea that a flat backlog hides the whole, and that cutting along the outcome keeps value in each part. It shapes `ba-write-user-story` and `ba-prioritize-backlog`.

## License

MIT for this repository. See `LICENSE`.
