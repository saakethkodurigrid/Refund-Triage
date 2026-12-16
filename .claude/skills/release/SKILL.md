---
name: release
description: Cut a release of refund-triage. Bumps the version, writes the changelog and tags it. (This repo's CI has no deploy job; in a real project the tag would trigger one.)
disable-model-invocation: true
---
Follow these steps exactly, in order. Stop and ask the user if any step fails.

1. Check you're on main with a clean tree: `git status --porcelain` prints nothing and
   `git branch --show-current` prints main. If not, stop and ask.
2. Run: `uv run pytest -q && uv run python scripts/check_checklist.py`
3. AC-5 load test. `tests/test_latency.py` only measures our code against the fakes, so
   the real p95 is checked here, against **staging** (never production), at the load in
   SPEC.md assumption A4. Ask the user to run the team's load tool, or to give you the
   result of a run from today. If p95 is 800 ms or more, stop: the release is blocked.
   Otherwise add the result to the AC-5 Evidence cell in CHECKLIST.md, for example
   `staging load test <date> · p95 <n> ms`.
4. Ask the user for the new version number. Set it in pyproject.toml.
5. Add a CHANGELOG.md entry: one line per merged pull request since the last tag
   (`git log --oneline <last tag>..HEAD`), user-facing changes only.
6. Commit: `git commit -am "Release v<version>"`.
7. Tag and push the tag: `git tag v<version> && git push origin v<version>`.
   Deploys run from the tag in the client's pipeline (this training repo has none). Never
   deploy from your laptop.
