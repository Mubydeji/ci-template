# ci-template

[![CI](https://github.com/Mubydeji/ci-template/actions/workflows/ci.yml/badge.svg)](https://github.com/Mubydeji/ci-template/actions/workflows/ci.yml)

A small starter that gives a Python repo the same checks every time. Copy it into a new repo and the checks run on the first push.

## What runs on every push

| Job | What it does |
| --- | --- |
| test | Runs pytest on Python 3.11, 3.12 and 3.13, with full git history checked out |
| security | Scans every commit for secrets with gitleaks, then runs `scripts/check_authors.sh` |
| fresh-clone | Clones the repo from GitHub into an empty folder and runs `make test`, to prove a stranger can run it |

`scripts/check_authors.sh` fails the build if any commit names an AI tool as author, committer or co-author (including `Co-Authored-By` lines).

## Run it yourself

```
make test        # create .venv, install pinned dev tools, run pytest
make security    # author check + gitleaks over all history (needs gitleaks on PATH)
make all         # both
```

Install gitleaks 8.30.1 (checksum checked, Linux x64): `scripts/install_gitleaks.sh`.

Optional local hooks: `pip install pre-commit && pre-commit install --hook-type pre-commit --hook-type pre-push`.

## Use it in a new repo

1. Copy `.github/`, `scripts/`, `.gitleaks.toml`, `.pre-commit-config.yaml`, `Makefile`, `pytest.ini`, `requirements-dev.txt` and `.gitignore`.
2. Replace `app/` and `tests/` with your code and tests.
3. Set your git identity before the first commit: `git config user.name "Your Name"`.
4. Change the badge URL in the README to your repo.

## Notes

- Versions are pinned (pytest 9.2.0, gitleaks 8.30.1). Recheck them when you start a new repo.
- Licence: MIT.
- gitleaks uses its default rules. Add an allowlist in `.gitleaks.toml` only with a written reason.
