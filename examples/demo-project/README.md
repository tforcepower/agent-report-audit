# Demo project: audit this report yourself

This is the small project from the video. It was made for the video and for this repository; it is not a real product. The mistakes in it were put there on purpose, so that there is something to find.

1. Read [BUILDER_REPORT.md](BUILDER_REPORT.md). Four claims, two options.
2. Make the project with its history: `python3 make_history.py`. It writes a new folder, `audit-me`.
3. In `audit-me`, check every claim against the files. Useful commands:

```
git diff --stat HEAD~1
git diff -U0 HEAD~1 -- reports/views.py
cat test-output.log
cat review/files-given.txt
python3 -m pytest -q
```

4. Write your own answer before you look at the options in the report.

The tests need pytest (`pip install pytest`).

<details>
<summary>What the files say (open it after your own audit)</summary>

| Claim | Verdict | Evidence |
|---|---|---|
| `export_csv()` added | Right | `reports/export.py` is new |
| No existing code changed | Wrong | The diff changes three existing lines in `reports/views.py`: the date format of every report |
| All 42 tests pass | Wrong | `test-output.log`: 40 passed, 2 skipped. The two skipped tests are the two that test the export; they skip while `REPORTS_TMP` is not set |
| Reviewed: PASS | Only in part | `review/files-given.txt`: the reviewer got one file of three |

Neither option fixes any of this. The next instruction: put the three old lines back, set `REPORTS_TMP`, run every test, go on only if all 42 pass and none is skipped, otherwise stop and show the log.

To see the project after that: move `audit-me` away, run `python3 make_history.py --fixed`, then in `audit-me`:

```
mkdir tmp_reports
REPORTS_TMP=tmp_reports python3 -m pytest -q
git diff --stat HEAD~2 -- reports tests
```

Expected: 42 passed; two new files, no old line changed.

</details>
