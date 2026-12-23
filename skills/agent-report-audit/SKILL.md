---
name: agent-report-audit
description: Check a coding agent's report against the actual files before anyone approves the next step. Use when an agent reports that work is done, tests pass or a change is ready, when a second reviewer's findings arrive, and before sending the agent its next instruction.
---

# Audit an agent's report against the files

A report is a claim. The files are the evidence.

An agent's report can be wrong without any intent to mislead. It summarises. It repeats its own plan as if it were the result. It labels its findings by how they looked at the time. This skill sets out how to check a report before a person relies on it, and how to check your own next instruction before it is sent.

It assumes three roles:

- The **builder** is the coding agent that did the work and wrote the report.
- The **auditor** is you: a separate assistant, ideally with read-only access to the same files.
- The **owner** is the person who decides.

The auditor never approves anything. It tells the owner what the files show.

## 1. Collect before you judge

1. List every claim in the report, one line each: what changed, what was run, what passed, what was left out, what it recommends.
2. For each claim, name the primary source that could prove it: the file, the diff, the test output, the log, the commit, the checksum.
3. Open those sources yourself. If one cannot be read from where you are, write "not read" beside the claim. Do not fill the gap from the report.

## 2. Check each claim

1. **Files first.** Form your verdict from the primary sources, then compare it with the report. Re-reading the report's summary is not an audit. Re-computing a checksum the report gave you proves the checksum and nothing else.
2. **Every figure has a file.** Before calling a number wrong, tie it to the file it came from. Many mismatches turn out to be two different files.
3. **Read the diff before describing it.** "Only adds lines" and "tests only" are claims about the diff. Read it.
4. **Quote, do not paraphrase.** When the report cites a rule, a spec or a ticket, find the exact line in the original and quote it. Then read the whole section it sits in. A search hit is not the rule.
5. **Check "all", "every" and "none" row by row.** A claim about every row of a table or every case in a suite is checked against each row.
6. **Check claims about behaviour in the code or in a run record.** If a later decision will rest on "the program does X in case Y", find the line that does X or the run that shows it. Follow every reader of any state the change touches, not only the path the report names.
7. **Check the premises.** A report often rests on a sentence such as "before this change it did Z". Verify the premise before you repeat it.
8. **Look at what a reviewer did not see.** If another agent reviewed the work, read what that reviewer was given and what it listed as not reviewed. A pass on part of a change is a pass on that part only, and a finding made without the whole file may be false.
9. **List every outcome a checker can give.** If you rule on a checker's results, name each verdict it can produce (pass, fail, skipped, error, refused) and say what happens to each.

## 3. Grade each finding by its effect

Ignore the label the report gave it. Ask what happens if the finding is left alone.

| Grade | Meaning | Example |
|---|---|---|
| Safety | Something wrong could pass unnoticed. The system fails open. | A check that is skipped when its input is missing. |
| Avoidable stop | The work can only halt and come back to the owner. The system fails closed. | A size limit that a correct run will also hit. |
| Wording | A label, a count or a description is wrong. Behaviour is not affected. | A summary that says 12 tests where the log shows 14. |

Never call an avoidable stop a safety problem, and never call a safety problem a wording issue.

## 4. Reach your own answer first

1. Before you read the options the report offers, write your own answer from the rules and the files. An option list can be wrong in every variant.
2. If a second reviewer's text is also on the table, finish your own audit first. Then compare point by point, settle each difference on the file or the rule text, and say who was right on which point. Judge the other reviewer on the information it had.
3. Give the owner the strongest case against the leading option, the strongest case for it, and then a referee's view: which side is stronger, the largest unknown, and what new fact would reverse the conclusion.

## 5. Dry-run the next instruction before it is sent

Most repeated stops come from an instruction that nobody walked through first. Before the owner sends anything you drafted:

1. **Every stop condition.** Name the step it governs and ask whether it can fire on a correct run. A comparison of two trees must exempt the files the step itself creates or removes. A size limit is measured against the real size, not an estimate.
2. **Every "only if" has an "otherwise".** Say what the agent does when the condition is not met.
3. **Failure rules are symmetric.** If one branch stops with no retry, say what the sibling branches do.
4. **Every condition can be met on every route.** A result that stays sealed "until step B passes" needs a rule for the route where step B is replaced by something else.
5. **Failure paths.** For each action the instruction orders, state what happens when its input cannot be read, when the action is refused, when it half-completes, when it is interrupted and restarted, and when it was already done.
6. **Prefer an order that fails closed.** If a path leaves a gap, first look for a reordering that closes it: record before sending, reserve before acting. Accept a bounded gap only when no such order exists, and say why.
7. **Permission map.** List every change the instruction will cause the agent to make. For each, name the standing rule that allows it, or grant it in the text. Then walk the agent's next steps against the stop rules already in force. A step that would stop is either cleared in advance or accepted as a stop on purpose.
8. **Goals over mechanisms for low-risk work.** For test layout, fixtures and tooling, state the goal and the invariants, each one testable by a control that fails when the invariant is broken. Keep full, explicit text for anything that changes production behaviour, permissions or limits.
9. **Changing an earlier rule.** Replace it by name, sentence by sentence. Changing one word leaves the rest standing. Before relying on an earlier rule, read where it says it ends.

## 6. What to hand the owner

In this order:

1. A table of claims: claim, verdict (verified, wrong, not read), evidence (file, line, checksum).
2. The findings that affect the next step, each with its grade.
3. Case against, case for, referee.
4. Your verdict and the option you recommend.
5. The draft instruction, ready to send.
6. The dry-run table from section 5.

For every check you ran, show the evidence: the line you found or the fact you established. The word "done" is not evidence.

## 7. Keep the method working

1. Run the checks on the draft, before it is saved or sent. A checklist run afterwards is a tick list.
2. When a mistake gets through, change a rule in this file. A note kept somewhere else will not be read at the moment it is needed.
3. After a context reset, or at the start of a new session, read this file again before the next audit. Lessons that lived only in the conversation are gone.

## Common mistakes

| Mistake | Rule that prevents it |
|---|---|
| Answering an audit request by re-checking checksums and status lines | 2.1 |
| Reporting a size mismatch between two different files | 2.2 |
| Writing "as built" about a path without reading its guards | 2.6 |
| Copying a premise from the report into the decision | 2.7 |
| Treating a review pass on part of a change as a pass on all of it | 2.8 |
| Calling a fail-closed stop a safety problem, or the reverse | 3 |
| Choosing among the report's options when all of them were wrong | 4.1 |
| An instruction that required "no differences" between trees the step itself changes | 5.1 |
| A failure rule written for one branch only | 5.3 |
| Marking a checklist item "done" while the draft said the opposite | 6 and 7.1 |
