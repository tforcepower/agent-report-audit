# agent-report-audit

A skill for AI assistants: check a coding agent's report against the actual files before anyone approves the next step.

## The problem

Coding agents write confident reports: "implemented", "all tests pass", "no other files changed". Most of the time the report is right. When it is wrong, it is wrong in ways that are hard to see from the report itself: a summary that repeats the plan, a figure taken from a different file, a review that passed on half of the change. If a person approves the next step on the strength of the report alone, the next step is built on the error.

## What the skill does

It gives a second assistant, the auditor, a fixed method:

1. Check each claim against the primary files, and say which claims could not be checked.
2. Grade each finding by its effect: could something wrong pass unnoticed, or can the work only stop?
3. Reach its own answer before reading the options the report offers.
4. Dry-run the next instruction for conditions that would stop a correct run.
5. Hand the owner evidence, never the word "done".

The auditor does not approve anything. The person who owns the work decides.

## Install

The skill is one folder with one file. Copy `skills/agent-report-audit` into the skills directory your assistant reads.

For Claude Code that is `~/.claude/skills/` for all your projects, or `.claude/skills/` inside one project. Other assistants that load `SKILL.md` folders work the same way; check their documentation for the path.

## Use

Give the auditor read access to the same files as the builder. Read-only is enough, and safer. Then paste the builder's report and ask for an audit, for example:

```
Audit this report against the files before I approve the next step.
```

The auditor replies with the six parts listed in section 6 of the skill: a table of claims, graded findings, the case against and for, a verdict, a draft instruction and a dry-run table.

It works best when the auditor is a separate session from the builder, so that it does not inherit the builder's assumptions.

## What is in this repository

| Path | What it is |
|---|---|
| `skills/agent-report-audit/SKILL.md` | The skill |
| `examples/example-audit.md` | A short, made-up example of a report and its audit |
| `examples/demo-project/` | The small demo project from the video: a report with mistakes in it, to audit yourself |
| `LICENSE` | MIT licence |

## Limits

- It is a method, not a program. Nothing here runs by itself.
- An audit costs time and tokens. Use it where a wrong approval is expensive.
- The auditor is also an AI and can be wrong. The skill makes it show its evidence so that a person can check the check.
- It needs access to the files. Without that it can only tell you what it could not verify.

## Where it comes from

This method comes from the day-to-day work of building a high-reliability system with an AI coding agent, where every agent report was checked against the files before the owner approved the next step.

## Licence

MIT. See [LICENSE](LICENSE).
