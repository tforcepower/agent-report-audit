#!/usr/bin/env python3
"""Builds the project as a git repository with its history, so that you can audit the report yourself.

  python3 make_history.py            makes the folder audit-me: before the change, then the builder's change
  python3 make_history.py --fixed    adds the correction that the audit asks for

Needs git. It writes only into the new folder audit-me, next to this file, and refuses if that folder exists.
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "audit-me")


def put(source, target):
    os.makedirs(os.path.dirname(os.path.join(OUT, target)), exist_ok=True)
    shutil.copyfile(os.path.join(HERE, source), os.path.join(OUT, target))


def commit(who, text):
    git("add", "-A")
    git("-c", f"user.name={who}", "-c", f"user.email={who}@example.invalid", "commit", "-q", "-m", text)


def git(*args):
    subprocess.run(["git", "-C", OUT, *args], check=True)


def main(argv):
    if argv not in ([], ["--fixed"]):
        print(__doc__)
        return 2
    if os.path.exists(OUT):
        print("STOP: the folder audit-me exists already. Move it away first.")
        return 1
    os.makedirs(OUT)
    git("init", "-q")
    with open(os.path.join(OUT, ".gitignore"), "w", encoding="utf-8") as f:
        f.write("__pycache__/\n.pytest_cache/\n*.pyc\n")
    for name in ("reports/__init__.py", "tests/__init__.py", "tests/test_views.py"):
        put(name, name)
    put("before/views.py", "reports/views.py")
    commit("team", "Reports page: views and their tests")
    for name in ("reports/export.py", "reports/views.py", "tests/test_export.py", "review/files-given.txt", "test-output.log"):
        put(name, name)
    commit("builder-agent", "Add CSV export to the reports page")
    if argv:
        put("before/views.py", "reports/views.py")
        commit("builder-agent", "Keep the old date format")
    print("made audit-me. Now read BUILDER_REPORT.md and check it against audit-me.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
