# Exercise · 30 minutes, on your own

A new client, a new brief. Use what's in this repo; don't copy its code.

## The brief

> **From:** Priya Raman, Head of Customer Care, Fabrikam Logistics
> **Subject:** Late delivery credits
>
> Hi,
>
> Customers keep complaining about late parcels. We'd like to give them a credit automatically
> when we're late, but not for every tiny delay, and nothing silly for premium customers. Our
> tracking system is a bit flaky. Can we have something before peak season?
>
> Priya

## What to do

1. **Spec (10 min).** New folder, new git repo, next to `refund-triage` and not inside it.
   If your terminal is still in `refund-triage`, step out first:
   `cd .. && mkdir late-credits && cd late-credits && git init`.
   Copy the starter kit in with the commands in [starter-kit/README.md](../starter-kit/README.md)
   (the path there, `"../refund-triage/starter-kit/"`, works as is from `late-credits`).
   Then open `.claude/settings.json` and cut the `"Stop"` block out: everything from
   `"Stop": [` down to the `],` that closes it, **comma included**. Keep it in a scratch file.
   Check the file still parses with `python3 -m json.tool .claude/settings.json` (it prints the
   settings back; an error means a comma or bracket is wrong, and then no hooks load at all).
   The Stop hook is on as soon as it's in settings, and with no tests yet it would
   send Claude back every time it stops to ask you a question. Ask your agent to
   interview you and write `SPEC.md` (or use the `writing-client-specs` skill). At least five
   numbered, testable criteria. Write down every assumption you made for Priya to confirm.
2. **Checklist (3 min).** Turn the criteria into `CHECKLIST.md`.
3. **One slice (12 min).** Pick two criteria. Tests first (red), then code (green). Break the code
   on purpose once to prove one test catches it. If you build it in Python and the folder has
   no Python project yet, set one up first:
   `uv init --bare && uv add --dev pytest ruff` (creates `pyproject.toml` and installs pytest,
   plus ruff for the format hook).
4. **Gate (5 min).** This needs step 3's passing tests: without them the gate stops at "pytest
   isn't installed" or "no tests found yet" and never reaches the checklist. Turn on the Stop hook: paste the `"Stop"` block back into
   `.claude/settings.json`, with its comma, just before `"SessionStart"` (check it with
   `python3 -m json.tool .claude/settings.json`). If your
   tests don't run with `uv run pytest`, change the command in `.claude/hooks/stop_gate.py`
   first. **Don't commit yet:** the gate only checks when something in the folder has changed
   (`git status` isn't clean). With everything committed it assumes Claude was only answering a
   question and lets it stop ([HOOKS.md §3](HOOKS.md#3-the-four-hooks-in-this-repo)).
   Then ask the agent "are we done?" with one row still open. Watch it get sent back with the
   open rows. Claude will then start working on those rows on its own: press **Esc** once
   you've seen it sent back, unless you want it to carry on.

## Bring to the next session

- `SPEC.md`, `CHECKLIST.md` with evidence for your two rows, and the test you proved by breaking the code.
- Two sentences: what your agent guessed wrong before you had a spec.
