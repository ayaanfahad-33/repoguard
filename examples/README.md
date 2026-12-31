# Example workflow

Run RepoGuard against a checked-out project and save a Markdown report:

```bash
repoguard /path/to/project --format markdown --output repository-health.md
```

Use the JSON format when another script needs structured findings:

```bash
repoguard /path/to/project --format json --output repository-health.json
```
