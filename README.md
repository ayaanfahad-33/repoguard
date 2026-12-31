# RepoGuard

**A lightweight, offline-first health checker for open-source repositories.**

RepoGuard checks whether a repository contains common project-maintenance files and produces a transparent score with actionable recommendations. It is designed for maintainers who want a quick, repeatable checklist without sending source code to a third-party service.

> RepoGuard is an early-stage project. Its score is a practical checklist, not a security certification, quality guarantee, or measure of project popularity.

## Features

- Runs locally; no network access or API token required.
- Checks for a README, license, tests, CI, contribution guide, security policy, code of conduct, changelog, `.gitignore`, and examples.
- Produces readable text, Markdown, or JSON reports.
- Supports `--fail-under` for use in local scripts and CI.
- Does not modify the audited repository.

## Requirements

- Python 3.10 or newer
- No runtime dependencies

## Install from source

```bash
git clone https://github.com/ayaanfahad-33/repoguard.git
cd repoguard
python -m pip install .
```

For development:

```bash
python -m pip install -e ".[dev]"
pytest
```

## Usage

Check the installed version:

```bash
repoguard --version
```

Audit the current directory:

```bash
repoguard .
```

Audit another project and print JSON:

```bash
repoguard ../my-project --format json
```

Write a Markdown report:

```bash
repoguard . --format markdown --output repository-health.md
```

Fail a CI job if the score is below 70%:

```bash
repoguard . --fail-under 70
```

Exit codes: `0` means success (and threshold met, if supplied); `1` means the requested score threshold was not met; `2` means invalid arguments or an audit/output error.

## Design and privacy

RepoGuard is intentionally conservative: it reads repository paths and metadata needed for the checklist, does not execute project code, does not call remote services, and does not edit the audited directory. Reports include the local path by default, so review a report before sharing it publicly.

## What the score means

RepoGuard awards 100 points across ten file-presence checks. Each check is visible in the report with its weight and recommendation. The tool only checks whether expected paths exist; it does not inspect whether their contents are correct, whether tests pass, or whether a project is secure.

| Check | Weight |
|---|---:|
| Project overview (README) | 15 |
| Open-source license | 15 |
| Automated tests | 15 |
| Continuous integration | 10 |
| Contribution guide | 10 |
| Security policy | 10 |
| Code of conduct | 5 |
| Changelog | 5 |
| `.gitignore` | 5 |
| Usage examples | 10 |
| **Total** | **100** |

## Roadmap

- [ ] Optional GitHub API mode for repository metadata and workflow status
- [ ] Configurable checks and weights
- [ ] HTML report output
- [ ] Baseline comparison between reports
- [ ] Additional package ecosystem checks

## Contributing

Bug reports, documentation improvements, tests, and focused feature proposals are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Security

Please do not report vulnerabilities in public issues. Follow [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
