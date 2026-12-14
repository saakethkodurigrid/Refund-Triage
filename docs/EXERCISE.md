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

1. **Spec (10 min).** New folder, new git repo (`mkdir late-credits && cd late-credits && git init`).
   Copy the starter kit in with the commands in [starter-kit/README.md](../starter-kit/README.md).
   Then open `.claude/settings.json` and cut the whole `"Stop": [ … ]` block out (keep it in a
   scratch file). The Stop hook is on as soon as it's in settings, and with no tests yet it would
   send Claude back every time it stops to ask you a question. Ask your agent to
   interview you and write `SPEC.md` (or use the `writing-client-specs` skill). At least five
   numbered, testable criteria. Write down every assumption you made for Priya to confirm.
2. **Checklist (3 min).** Turn the criteria into `CHECKLIST.md`.
3. **One slice (12 min).** Pick two criteria. Tests first (red), then code (green). Break the code
   on purpose once to prove one test catches it.
4. **Gate (5 min).** Turn on the Stop hook: paste the `"Stop"` block back into
   `.claude/settings.json` (check it with `python3 -m json.tool .claude/settings.json`). If your
   tests don't run with `uv run pytest`, change the command in `.claude/hooks/stop_gate.py`
   first. Then ask the agent "are we done?"
   with one row still open. Watch it get sent back.

## Bring to the next session

- `SPEC.md`, `CHECKLIST.md` with evidence for your two rows, and the test you proved by breaking the code.
- Two sentences: what your agent guessed wrong before you had a spec.
