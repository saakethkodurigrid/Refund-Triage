---
name: writing-client-specs
description: Turns a client brief, email or call notes into SPEC.md with testable acceptance criteria. Use when the user shares a brief or asks for a spec, requirements or acceptance criteria.
---
# Writing a client spec

1. Read the brief. List every gap: limits and amounts, users, what happens on failure,
   dates and load, data rules (PII, regions).
2. Interview the user one question at a time. Give 2–4 options and your recommendation.
   Pick questions from references/question-bank.md that the brief leaves open.
   Never answer a business question yourself: unknowns go under Open questions.
3. Write SPEC.md with these sections, in this order:
   Goal, Users, Scope (In / Out), Assumptions (confirm with <client>),
   Acceptance criteria, Non-functional, Open questions.
4. Write each acceptance criterion as `AC-<n>. WHEN/IF/WHILE/WHERE … the <system> SHALL …`,
   with one number or exact value a test can check (references/ears-patterns.md).
5. Run `python3 ${CLAUDE_SKILL_DIR}/scripts/check_spec.py SPEC.md`.
   Fix everything it reports and run it again. Finish only when it passes.
6. Tell the user which assumptions and open questions need the client's answer.
