# Progress

Short notes so the next chat (or the next engineer) can pick up without the old conversation.
Newest first.

- 16 Dec · Third dry run, with live Claude Code and Codex sessions. Step-2 Check now looks for
  "Loaded tests/CLAUDE.md" in the chat (/context doesn't list it). README: trust-prompt keys,
  /exit and /clear, learners never push here, Codex symlink and its limits. Walkthrough notes
  for step-2 notes naming later files, AC-4 at its tag, 4a replay-only, step-6 extra gaps,
  disable-model-invocation isn't a lock, step-9 diff limited to lesson files. Hooks: stop_gate
  says when pytest isn't installed; format_after_edit reports any ruff failure (exit 1). Starter
  kit .gitignore covers .venv and caches. Glossary extended. No GitHub setting changed.
- 15 Dec · Second beginner dry run. Starter kit now ships a .gitignore (.env, LOCK_TESTS) and a
  quoted relative rsync path; exercise starts next to refund-triage. Walkthrough: step-2 check
  names a file that exists at the tag, "Do" at a tag must be stashed before moving on, CI wording.
  README: trust prompt, uv.lock note. spec-reviewer takes a named range. protect_files blocks
  .env.* in any folder; check_spec flags support/handle only as verbs. Glossary extended.
- 15 Dec · Fixed a beginner dry run's findings. Docs: Stop-gate and comma advice in the exercise
  and starter kit, replay mode stays on its branch, Dana's interview answers in step 1, LOCK_TESTS
  undo in step 5, step-6 review diff and step-7 brief made runnable, glossary extended. Hooks and
  skill (both copies): check_spec.py fails on `<…>` placeholders, `.env.example` is editable,
  stop_gate says "no tests found yet", format_after_edit says when it can't format. AC-4 now
  names a value. No app or test change.
- 14 Dec · Made beginner-ready. uv.lock is no longer tracked (now gitignored): older step
  tags don't have it, so `uv run` at a tag created one and `git checkout main` then aborted.
  The weekly CI run catches dependency breakage instead. Added a README "Start here" section,
  docs/GLOSSARY.md and walkthrough Step 9 (tag `step-9-audit`). Starter-kit: generic ALWAYS.md,
  PROGRESS template, a copy command that never overwrites, and Stop-hook advice. Silenced
  Starlette's test-client deprecation warning.
- 11 Dec · Audit against what the repo teaches. Mutation-tested the suite: 4 breakages passed
  all 12 tests. Added real-client tests (AC-3, AC-4, AC-6, AC-7), flagged + over limit (AC-7),
  and the contract tests from PLAN.md step 6, so all 7 known breakages now fail a test (20 tests).
  Release skill now has the staging load test for AC-5. Added CI (.github/workflows/ci.yml).
  Spec gaps raised as Q3–Q5, not fixed in code. Force-push deny rules widened.
- 11 Dec · Prepared for sharing: committed uv.lock (fresh clones get tested versions and a
  clean `git status`), real clone URL in README, checklist command is now `uv run python …`
  (stock macOS has no `python`). No behaviour change; all checks pass.
- 11 Dec · Review done (REVIEW.md): GBP test added, retries removed. All rows Done.
- 11 Dec · Steps 1–5 of PLAN.md built. AC-1 to AC-7 pass.
- 11 Dec · SPEC.md drafted from Dana's email and the interview. Waiting for her sign-off on A1–A4.

## Next
- Get Dana's answers to Q1–Q5 in SPEC.md. Q3–Q5 change behaviour: add criteria, then tests.
- Load test against staging before release (see .claude/skills/release).
