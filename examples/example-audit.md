# Example audit (made up)

Everything below is invented to show the shape of an audit. The project, the files and the figures do not exist.

## The builder's report

> Task: add CSV export to the reports page.
>
> - Added `export_csv()` in `reports/export.py` (new file).
> - No existing code changed.
> - All 42 tests pass.
> - Reviewed by a second agent: PASS.
>
> Options: A, merge now. B, merge after renaming the function.
> Recommended: A.

## The audit

### 1. Claims

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | `export_csv()` added in a new file | Verified | `reports/export.py` exists, 61 lines; the function starts at line 12 |
| 2 | No existing code changed | Wrong | The diff changes 3 existing lines in `reports/views.py` (lines 88 to 90): the date format passed to every report, not only to the export |
| 3 | All 42 tests pass | Wrong | `test-output.log`: 40 passed, 2 skipped, 0 failed. The 2 skipped tests are the two new export tests; they skip when a temp-folder variable is unset |
| 4 | Reviewed by a second agent: PASS | Verified, for part of the change | The reviewer was given `reports/export.py` only. `reports/views.py` is on its "not reviewed" list |
| 5 | Ready to merge | Not supported | Follows from 2, 3 and 4 |

### 2. Findings that affect the next step

| Finding | Grade | Why |
|---|---|---|
| The new tests skip when the variable is unset, and the run counts a skip as success | Safety | The export could be broken and the run would still be green |
| The date-format change in `views.py` reaches every report | Safety | Behaviour changed outside the stated task, and no reviewer saw it |
| The report says 42 passed; the log says 40 passed and 2 skipped | Wording | The count is wrong. The real problem is the first finding |

### 3. Case against, case for, referee

- **Against merging now:** the only tests of the new code did not run, and a change that touches every report was neither declared nor reviewed.
- **For merging now:** the new function is small, matches the task and passed review on its own file.
- **Referee:** the case against is stronger. The largest unknown is whether any existing report depends on the old date format. Two facts would reverse the conclusion: the two export tests running and passing, and a review that covers `views.py`.

### 4. Verdict

Do not merge yet. Neither option in the report fits: both assume the change is complete and reviewed. The auditor's own answer, written before reading the options, was "prove the new tests run, and account for every changed line".

### 5. Draft instruction for the builder

> 1. Make the two export tests fail, not skip, when the temp-folder variable is unset.
> 2. Either move the date-format change out of this task, or list every report that reads the format and add a test for each.
> 3. Send the whole diff to review, `views.py` included.
> 4. Report again with the test log attached.
>
> If step 2 finds a report that depends on the old format, stop and say which one. Otherwise continue to step 3.

### 6. Dry run of that instruction

| Condition in the instruction | Can it fire on a correct run? | Result |
|---|---|---|
| "fail, not skip, when the variable is unset" | No. On a correct set-up the variable is set | Keep |
| "stop if a report depends on the old format" | Yes, and that is intended: the owner must choose | Keep, as a stop on purpose |
| "otherwise continue to step 3" | Not a stop; it is the "otherwise" for step 2 | Keep |
| "send the whole diff to review" | No. No size limit applies in this example | Keep |
