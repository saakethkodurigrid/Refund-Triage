# Walkthrough

One section per step. Each has: what broke, what you do (with the exact prompts), the files to
look at, and how to check it worked. Prompts are written for Claude Code; they work in Codex and
OpenCode too unless a section says otherwise.

Tip: start each step in a **new chat**. The files carry the memory, not the conversation.

New to all this? Read the [glossary](GLOSSARY.md) first (5 minutes), and the "Start here"
section of the [README](../README.md).

---

## Step 0: just prompt

`git checkout step-0-just-prompt`

What most people do:

```
Build me a refund triage API for Northwind returns
```

Look at `app/main.py` and `tests/test_main.py`. Run `uv run pytest -q`: "all tests pass". Now read what
the client actually wanted. The email is vague ("big ones should get a human look"); the exact
rules came out of the interview and are in the spec from a later tag:
`git show step-1-spec:SPEC.md`. Then ask of the step-0 code: does it send a $620 refund to a
person (AC-1)? Does a missing order_id return 400 (AC-2)? Does it convert EUR (AC-4)?
It doesn't, because nobody told it. The one test only checks for a 200.

**Lesson:** the agent filled every gap with a guess. Reasonable, but not the client's.

---

## Step 1: the spec

`git checkout step-1-spec` · files: `docs/client-email.md`, `SPEC.md`

**Do:** in a new chat:

```
Read docs/client-email.md. Interview me until you could write the spec.
Ask one question at a time, with options and your recommendation. Then write SPEC.md.
```

Answer the questions. You play Dana, the client. What she can tell you for sure:

> - Over **$500** goes to a person.
> - Refunds come in USD, **EUR and GBP**.
> - Some customer accounts are **flagged**; those need a person.
> - No order_id → **400**. An order that doesn't exist → **404**.
> - If the Orders system takes more than **2 seconds**, send the refund to a person.
> - Answer within **800 ms** for 95% of requests.

What she isn't sure of. If Claude asks, say "probably, but let me check" so these become
**assumptions** for her to confirm (A1–A4 in the repo's spec):

> - Whether the $500 limit applies after converting EUR and GBP to USD.
> - Whether exchange rates come from Finance's daily feed.
> - Whether a flagged account goes to a person whatever the amount.
> - Whether "before the January sale" means production by 2 January, at up to 10,000 requests a day.

Anything else: "I don't know yet". That becomes an open question.
Your spec won't match the repo's word for word; the numbers should. Claude writes yours over the
repo's `SPEC.md`, so `git diff SPEC.md` shows exactly how they differ. Before you check out
step 2, put yours aside with `git stash` or throw it away with `git checkout -- .`, or git
carries it into the next steps (see "How to do one step" in the README).
The same goes for every step's "Do". Then read `SPEC.md` and check:
- **Assumptions** are your guesses, written down to confirm with the client.
- **Acceptance criteria** are numbered (`AC-1`…) and each one is testable: a script could say pass or fail.
- **Out of scope** is explicit.
- **Open questions** go back to the client, not to the model.

Criteria use the EARS pattern: `WHEN … the API SHALL …`, `IF … THEN the API SHALL …`.
See `.claude/skills/writing-client-specs/references/ears-patterns.md` (from step 7).

**Check:** every criterion contains a value a test can assert (an amount, a status code, a reason code, a time).
The repo's own AC-4 fails this at this tag: "convert it to USD" names no value. The version on
`main` adds one; see it with `git diff step-1-spec main -- SPEC.md`.

---

## Step 2: notes for the agent

`git checkout step-2-notes` · files: `AGENTS.md`, `CLAUDE.md`, `tests/CLAUDE.md`,
`app/api/CLAUDE.md`, `.claude/rules/models.md`

**What broke without them:** a new session guessed the test command, copied the old rates in
`legacy/fx_old.py`, and hard-coded exchange rates. None of that is in the code.

**Do:**
1. Run `/init`, then delete every line the agent could work out by reading the repo.
   Test for each line: *would deleting it cause a mistake?* No → delete.
2. Keep: exact commands, misleading places (`legacy/`), decisions not in the repo (FX feed,
   gateway), gotchas (env vars).
3. Put the shared content in `AGENTS.md`. Make `CLAUDE.md` one line, `@AGENTS.md`, plus
   Claude-only notes. If both files exist and CLAUDE.md doesn't import AGENTS.md, Claude Code
   reads only CLAUDE.md.
4. Put folder-specific rules next to the folder: `tests/CLAUDE.md`, `app/api/CLAUDE.md`. They load
   the first time Claude works in that folder. `.claude/rules/models.md` loads only when Claude
   touches `app/models.py` (its `paths:` filter).

The notes at this tag were written for the finished project, so they name files that later
steps add (`tests/test_triage.py`, `app/fx.py`, `app/gateway.py`, `scripts/check_checklist.py`…).
Claude may point out they're missing. That's expected here.

**Check:** in Claude Code run `/context`: under *Memory files* it counts the files loaded at
the start (CLAUDE.md and the AGENTS.md it imports). Then ask Claude to read `tests/test_main.py`
(the only test file at this tag). Under that Read in the chat you'll see
`⎿ Loaded tests/CLAUDE.md`: the folder notes loaded when Claude touched the folder. (`/context`
won't add it to its list. Opening the file in your own editor doesn't count; Claude has to
read it.)

---

## Step 3: plan first

`git checkout step-3-plan` · files: `PLAN.md`, `docs/contract.md`

**What broke without it:** "implement the spec" produced 14 files and 640 lines, including a Redis
cache nobody asked for.

**Do:** press **Shift+Tab** until you're in plan mode, then:

```
Read SPEC.md and docs/contract.md and propose a plan. No code yet.
```

Edit the plan: cut what isn't in the spec, add what's missing (here: contract tests). Ask Claude
to save it as `PLAN.md`. Then build **one plan step per chat**.

**Check:** you could explain every step of PLAN.md to the client.

---

## Step 4: checks

`git checkout step-4-checks` · files: `tests/test_triage.py`, `tests/test_latency.py`,
`CHECKLIST.md`, `scripts/check_checklist.py`, `app/`

**4a · Ask for tests first** (new chat). At this tag the tests already exist, so just read
them; run this prompt in replay mode, where they don't exist yet:

```
Write failing tests for AC-1, AC-2 and AC-3 in SPEC.md.
- One test per criterion, named after its ID (test_ac1_...)
- Include edge and error cases ($500 exactly, and just over)
- Use the fakes in tests/fakes/
- Don't write any implementation yet
```

**4b · Red, then green:**

```
Run the new tests. Don't fix anything.
```
They must fail. Then:
```
Make them pass. Show me the command you ran and its output.
```

**4c · Test the tests.** Weak tests pass even when the code is wrong.

```
Change REVIEW_LIMIT_USD to 5000 in app/triage.py, run the tests, then undo the change.
Which test should fail? Did it?
```
If nothing fails, the test only checks that a key exists. Make it assert the exact value.

**4d · Turn the spec into a checklist.** `CHECKLIST.md` has one row per criterion and an Evidence
column. Prompt:

```
Work through CHECKLIST.md one row at a time. Run the check for that row, paste the command
and its result into Evidence, then mark it Done. Never mark a row Done without evidence.
```

**4e · The checklist as a gate.** `uv run python scripts/check_checklist.py` exits 2 while any row is
open. In step 5 a Stop hook runs it automatically.

**Check:** `uv run pytest -q` passes and `uv run python scripts/check_checklist.py` prints *Checklist complete*.

---

## Step 5: guarantees

`git checkout step-5-guarantees` · files: `.claude/settings.json`, `.claude/hooks/*.py`, `.claude/ALWAYS.md`

**What broke without them:** CLAUDE.md said "never edit tests to make them pass". Claude read it,
then changed `assert r.status_code == 400` to `500` "to match current behaviour". CLAUDE.md is a
*suggestion*; the model decides. Hooks and deny rules are *guarantees*; Claude Code enforces them.

This repo has:

| What | Where | Effect |
|---|---|---|
| Deny rules | `permissions.deny` | Never read or edit `.env`; never force-push |
| PreToolUse hook | `protect_files.py` | Blocks `.env` edits always, and `tests/` edits while `.claude/LOCK_TESTS` exists. (The tags carry an older version: it also blocks `.env.example`, and blocks `.env.*` only in the project root. The version on `main` is the one HOOKS.md describes.) |
| PostToolUse hook | `format_after_edit.py` | Formats every edited Python file |
| Stop hook | `stop_gate.py` | When Claude tries to finish: tests must pass and the checklist must be complete |
| SessionStart (compact) | `cat .claude/ALWAYS.md` | Puts key rules back after compaction |

**Do:**
1. Read **[HOOKS.md](HOOKS.md)**. It walks through creating, testing and debugging a hook.
2. Lock the tests once you've reviewed them: `touch .claude/LOCK_TESTS`. Ask Claude to edit a
   test. It's blocked, and told to fix the code instead.
3. Break the code (`REVIEW_LIMIT_USD = 5000`) and ask Claude "are we done?". The Stop hook sends
   it back with the failing test, and Claude usually puts the limit back itself. If it
   hasn't, undo it with `git checkout -- app/`.
4. Unlock the tests before you move on: `rm .claude/LOCK_TESTS`. The lock file is ignored by
   git, so it stays put when you check out the next tag, and it would block the tests Claude
   writes in step 9.

**Check:** `/hooks` in Claude Code lists four hooks (three scripts in `.claude/hooks/` and one
`cat` command).

---

## Step 6: fresh review

`git checkout step-6-review` · files: `.claude/agents/spec-reviewer.md`, `REVIEW.md`

**Do:**

```
Use the spec-reviewer subagent to review the changes since step-5-guarantees
(git diff step-5-guarantees...HEAD) against SPEC.md and CHECKLIST.md.
Report gaps that affect correctness. Skip style.
```

(`REVIEW.md` was made on a working branch, where "review this branch" worked. You're on a tag,
so the reviewer's default comparison with `main` finds nothing. That's why the prompt names
the starting point.) At this tag the fixes are already in, so expect
the reviewer to confirm that the two gaps below are closed. It may also report new gaps, for
example that the 2 s limit applies to each phase of a call rather than the whole call, or that
no test checks the real Orders client. Those are real, and step 9 deals with them. Expect a few
approval prompts while it runs `git diff` and the tests; approve them.

The reviewer runs in its own context and hasn't seen the reasoning behind the code. In this repo
it found two real gaps (see `REVIEW.md`): GBP had no test, and the Orders client retried 3 times
(worst case 6 s instead of AC-6's 2 s). `git diff step-5-guarantees step-6-review` shows the fixes.

Why "skip style": a reviewer asked to find problems always finds some. Fix the gaps, not the nitpicks.
Claude Code also has `/code-review` built in.

---

## Step 7: skills

`git checkout step-7-skills` · files: `.claude/skills/`

Three skills:
- `writing-client-specs`: turns a brief into SPEC.md. Shows progressive disclosure: SKILL.md is
  short; `references/` and `scripts/check_spec.py` load only when a step needs them.
- `running-checks`: runs every check and reports evidence.
- `release`: manual only (`disable-model-invocation: true`), so Claude never starts it on its
  own; you start it by typing `/release`. That's all the field does. If you *ask* Claude to
  release, it can still read SKILL.md and follow the steps by hand. The real guards for
  side effects are deny rules and the approval prompts. Don't run `/release` here: it tags and
  pushes, and this repo isn't yours to push to.

**Do:** read **[SKILLS.md](SKILLS.md)**, then type `/skills` to see them, and try:

```
Here's a new brief from a client: the brief in docs/EXERCISE.md. Write the spec to
SPEC-late-credits.md, not SPEC.md, and run the check script on SPEC-late-credits.md.
```

Watch the `writing-client-specs` skill load, then its references, then the check script.
Afterwards, delete the practice spec: `rm SPEC-late-credits.md`.

---

## Step 8: tidy and safe

`git checkout step-8-safe` · files: `PROGRESS.md`, the Security section of `AGENTS.md`, `.env.example`

**Tidy:**
- One task per chat. `/clear` after two failed corrections and write a better prompt.
- Before you clear, write decisions into a file (`PROGRESS.md`). Rules said only in chat can be
  lost when the conversation is compacted.
- Use subagents for big searches so the reads don't fill your context.
- Turn off MCP servers you aren't using (`/mcp`): they take context even when idle.

**Safe:**
- No production keys where an agent can read them. `.env` is denied; use sandbox endpoints.
- Check a suggested package exists and is the one you meant before installing it.
- Read what you approve. After the twentieth "yes" you're not reviewing anymore.
- Text from tickets, web pages and client documents can contain instructions aimed at the
  agent. Treat it as data.
- Client code and data only go into tools the client and Grid Dynamics (see the
  [glossary](GLOSSARY.md)) have approved.

---

## Step 9: test the tests, for real

`git checkout step-9-audit` · files: `tests/test_orders_client.py`, `tests/test_fx.py`,
`tests/test_contract.py`, `SPEC.md` (Q3–Q5), `.github/workflows/ci.yml`

**What broke:** at step 8 everything said "done". Every checklist row had evidence, the
fresh review had passed, and all 12 tests were green. Then we broke the code on purpose, the
way step 4c teaches, and four breakages still passed every test:
- the Orders timeout changed from 2 s to 10 s (AC-6),
- exchange rates hard-coded instead of read from Finance's feed (AC-4),
- a flagged account with a $620 refund got `OVER_LIMIT` instead of `FLAGGED_ACCOUNT` (AC-7),
- `/health` and the response shape no longer matched `docs/contract.md`.

The tests only used fakes, so the real Orders and FX clients were never checked, and the
contract tests in PLAN.md step 6 were never written. Even the retry bug that step 6 fixed
could have come back unnoticed.

**Lesson:** evidence only proves what the tests check. "All green" is not "correct".

**Do (9a · find the holes):** in a new chat:

```
For each acceptance criterion in SPEC.md, make one small change to the code that should
break it. Run the tests after each change, then undo it with git checkout -- app/.
Give me a table: criterion, change, which test failed (or "none"). Don't commit anything.
```

**Do (9b · close them):** for every "none":

```
Write a test that fails on that change, named after its criterion. Use monkeypatch for the
real clients; never call the real Orders API or FX feed. Then redo the table from 9a.
```

**Do (9c · spec gaps go to the client):** some holes aren't test gaps but spec gaps.

```
Read .claude/skills/writing-client-specs/references/question-bank.md. Which of those
questions does SPEC.md leave unanswered? Add them under Open questions. Don't change the code.
```

That's where Q3–Q5 came from: what happens when Orders or the FX feed is down (today: a 500),
zero or negative amounts (today: auto-approved) and invalid input (a 422 the contract doesn't
list). Only Dana can decide those, so they wait in SPEC.md, not in code.

**CI:** `.github/workflows/ci.yml` runs the same checks as the Stop hook on GitHub, on every
pull request, every push to `main`, and once a week. That covers every agent and every person, and it catches a new library
release that breaks the repo. See the Actions tab on GitHub.

**Check:** `git diff step-8-safe step-9-audit --stat -- app tests SPEC.md CHECKLIST.md .github`
(the lesson's files: code, tests, spec, evidence, CI. The full diff also has a docs rewrite and
small settings changes). Then set `ORDERS_TIMEOUT_SECONDS = 10`
in `app/orders_client.py`, run `uv run pytest -q`, and see `test_ac6_real_client_one_call_with_2s_timeout`
fail. Undo with `git checkout -- app/`.
