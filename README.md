# sonarules

Download SonarCloud rules as individual Markdown files.

## Setup

```bash
# No dependencies beyond Python 3.8+

# Create a .env file with your credentials
echo 'SC_TOKEN=your_sonarcloud_token_here' > .env
echo 'SONAR_ORGANIZATION=your-org' >> .env
```

You can generate a token at https://sonarcloud.io/account/security.

## Usage

```bash
# List available languages
python download_rules.py --list-languages --org your-org

# Download all Python rules
python download_rules.py -l py -o your-org

# Download JavaScript rules to a custom directory
python download_rules.py -l js -o your-org -d my-rules

# Re-download everything (default skips existing files)
python download_rules.py -l py -o your-org --full

# Slower requests (500ms between pages)
python download_rules.py -l java -o your-org --delay 0.5
```

## Options

| Flag | Description |
|------|-------------|
| `-l`, `--language` | Language key (`py`, `js`, `ts`, `java`, `go`, etc.) |
| `-o`, `--org` | SonarCloud organization key |
| `-t`, `--token` | API token (or use `SONAR_TOKEN` / `SC_TOKEN` env var) |
| `-d`, `--output` | Output directory (default: `./rules/<language>/`) |
| `-f`, `--full` | Re-download all rules, overwriting existing files |
| `--delay` | Seconds between API page requests (default: `0.2`) |
| `--list-languages` | Print available language keys and exit |

## Output

```
rules/
  py/
    _INDEX.md          # Table of all rules with links
    python_S100.md     # One file per rule
    python_S101.md
    ...
```

Each rule file contains: metadata (key, type, severity, tags, impacts), description, code examples, and parameters.

## Resume

By default the script **skips rules that already exist on disk**, so you can safely interrupt and re-run. Use `--full` / `-f` to force a full re-download.

Writes are atomic (temp file + rename) so interrupted downloads won't leave corrupted files.
