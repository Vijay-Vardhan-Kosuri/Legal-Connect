# GitHub Collaboration Workflow

- **Branch Policy**: Only `main` is a permanent branch. No `develop`, `developer1`, or `developer2` static branches are used.
- **Feature Branches**: Both developers create short-lived feature branches from `main` using `scripts/developer_1.py` or `scripts/developer_2.py` and open PRs targeting `main`.
- **Authentication**: Tokens are read exclusively from `DEVELOPER_1_GITHUB_TOKEN` and `DEVELOPER_2_GITHUB_TOKEN` environment variables.
- **Roadmap**: See [docs/PR_AND_COMMIT_ROADMAP.md](docs/PR_AND_COMMIT_ROADMAP.md) for all 110 planned PRs and commits.
