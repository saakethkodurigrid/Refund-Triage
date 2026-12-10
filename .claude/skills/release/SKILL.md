---
name: release
description: Cut a release of refund-triage. Bumps the version, writes the changelog and tags it so CI deploys.
disable-model-invocation: true
---
Follow these steps exactly, in order. Stop and ask the user if any step fails.

1. Check you're on main with a clean tree: `git status --porcelain` prints nothing and
   `git branch --show-current` prints main. If not, stop and ask.
2. Run: `uv run pytest -q && python scripts/check_checklist.py`
3. Ask the user for the new version number. Set it in pyproject.toml.
4. Add a CHANGELOG.md entry: one line per merged pull request since the last tag
   (`git log --oneline <last tag>..HEAD`), user-facing changes only.
5. Commit: `git commit -am "Release v<version>"`.
6. Tag and push the tag: `git tag v<version> && git push origin v<version>`.
   CI deploys from the tag. Never deploy from your laptop.
