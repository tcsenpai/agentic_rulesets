#!/usr/bin/env python3
"""
Download all SonarCloud rules for a given language and save each as a Markdown file.

Usage:
    python download_rules.py --language py
    python download_rules.py --language js --org my-org
    python download_rules.py --language ts --org my-org --token squ_xxxx
    python download_rules.py --list-languages

Environment variables (alternative to CLI args):
    SONAR_TOKEN        - SonarCloud API token
    SONAR_ORGANIZATION - SonarCloud organization key
"""

import argparse
import json
import os
import re
import sys
import time
import urllib.request
import urllib.parse
import urllib.error
from html.parser import HTMLParser
from pathlib import Path


def load_dotenv(path=".env"):
    """Load key=value pairs from a .env file into os.environ."""
    env_path = Path(path)
    if not env_path.exists():
        return
    for line in env_path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            key, _, value = line.partition("=")
            os.environ.setdefault(key.strip(), value.strip())


BASE_URL = "https://sonarcloud.io/api"
PAGE_SIZE = 500  # max allowed by SonarCloud


class HTMLToMarkdown(HTMLParser):
    """Minimal HTML-to-Markdown converter for SonarCloud rule descriptions."""

    def __init__(self):
        super().__init__()
        self._md = []
        self._tag_stack = []
        self._list_type_stack = []
        self._list_counter_stack = []
        self._pre = False
        self._href = None

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        self._tag_stack.append(tag)

        if tag == "pre":
            self._pre = True
            self._md.append("\n```\n")
        elif tag == "code" and not self._pre:
            self._md.append("`")
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(tag[1])
            self._md.append(f"\n{'#' * level} ")
        elif tag == "p":
            self._md.append("\n\n")
        elif tag == "br":
            self._md.append("\n")
        elif tag == "ul":
            self._list_type_stack.append("ul")
            self._list_counter_stack.append(0)
            self._md.append("\n")
        elif tag == "ol":
            self._list_type_stack.append("ol")
            self._list_counter_stack.append(0)
            self._md.append("\n")
        elif tag == "li":
            depth = len(self._list_type_stack) - 1
            indent = "  " * depth
            if self._list_type_stack and self._list_type_stack[-1] == "ol":
                self._list_counter_stack[-1] += 1
                self._md.append(f"{indent}{self._list_counter_stack[-1]}. ")
            else:
                self._md.append(f"{indent}- ")
        elif tag == "a":
            self._href = attrs_dict.get("href", "")
            self._md.append("[")
        elif tag == "strong" or tag == "b":
            self._md.append("**")
        elif tag == "em" or tag == "i":
            self._md.append("*")
        elif tag == "blockquote":
            self._md.append("\n> ")
        elif tag == "table":
            self._md.append("\n")
        elif tag == "th":
            self._md.append("| ")
        elif tag == "td":
            self._md.append("| ")
        elif tag == "tr":
            pass

    def handle_endtag(self, tag):
        if self._tag_stack and self._tag_stack[-1] == tag:
            self._tag_stack.pop()

        if tag == "pre":
            self._pre = False
            self._md.append("\n```\n")
        elif tag == "code" and not self._pre:
            self._md.append("`")
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._md.append("\n")
        elif tag == "ul" or tag == "ol":
            if self._list_type_stack:
                self._list_type_stack.pop()
            if self._list_counter_stack:
                self._list_counter_stack.pop()
            self._md.append("\n")
        elif tag == "li":
            self._md.append("\n")
        elif tag == "a":
            self._md.append(f"]({self._href})")
            self._href = None
        elif tag == "strong" or tag == "b":
            self._md.append("**")
        elif tag == "em" or tag == "i":
            self._md.append("*")
        elif tag == "th":
            self._md.append(" ")
        elif tag == "td":
            self._md.append(" ")
        elif tag == "tr":
            self._md.append("|\n")
        elif tag == "thead":
            # Add separator row after header
            self._md.append("|---|\n")

    def handle_data(self, data):
        if self._pre:
            self._md.append(data)
        else:
            self._md.append(data)

    def get_markdown(self):
        text = "".join(self._md)
        # Clean up excessive newlines
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()


def html_to_md(html_str):
    if not html_str:
        return ""
    parser = HTMLToMarkdown()
    parser.feed(html_str)
    return parser.get_markdown()


def api_request(endpoint, params, token=None):
    url = f"{BASE_URL}/{endpoint}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url)
    if token:
        # SonarCloud uses token as basic auth username with empty password
        import base64
        credentials = base64.b64encode(f"{token}:".encode()).decode()
        req.add_header("Authorization", f"Basic {credentials}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"  API error {e.code}: {body[:300]}", file=sys.stderr)
        raise


def fetch_language_map(org, token=None):
    """Fetch available languages, return {key: name} and {lowercase_name: key} maps."""
    params = {"organization": org}
    data = api_request("languages/list", params, token)
    key_to_name = {lang["key"]: lang["name"] for lang in data["languages"]}
    name_to_key = {lang["name"].lower(): lang["key"] for lang in data["languages"]}
    return key_to_name, name_to_key


def resolve_language(language, org, token=None):
    """Resolve a language input (key or full name) to its API key.

    Returns (resolved_key, display_name) or exits with an error.
    """
    key_to_name, name_to_key = fetch_language_map(org, token)

    # Already a valid key
    if language in key_to_name:
        return language, key_to_name[language]

    # Try matching by full name (case-insensitive)
    lower = language.lower()
    if lower in name_to_key:
        resolved = name_to_key[lower]
        return resolved, key_to_name[resolved]

    # Try partial/fuzzy match
    candidates = [(k, n) for n, k in name_to_key.items() if lower in n]
    if len(candidates) == 1:
        resolved = candidates[0][0]
        return resolved, key_to_name[resolved]

    # No match
    print(f"Error: Unknown language '{language}'.", file=sys.stderr)
    if candidates:
        print(f"  Did you mean one of: {', '.join(f'{k} ({key_to_name[k]})' for k, _ in candidates)}?", file=sys.stderr)
    else:
        print(f"  Use --list-languages to see available keys.", file=sys.stderr)
    sys.exit(1)


def list_languages(org, token=None):
    key_to_name, _ = fetch_language_map(org, token)
    print(f"\nAvailable languages for organization '{org}':\n")
    print(f"  {'Key':<25} {'Name'}")
    print(f"  {'-'*25} {'-'*30}")
    for key in sorted(key_to_name, key=lambda k: key_to_name[k]):
        print(f"  {key:<25} {key_to_name[key]}")
    print(f"\n  Total: {len(key_to_name)} languages")


FIELDS = (
    "name,severity,status,tags,sysTags,lang,langName,"
    "htmlDesc,mdDesc,descriptionSections,cleanCodeAttribute,"
    "impacts,scope,repo,params"
)


def fetch_and_write_rules(language, org, output_dir, token=None, resume=False, delay=0.2):
    """Fetch rules page by page, writing each rule to disk immediately.

    Returns (written, skipped, total) counts.
    """
    page = 1
    written = 0
    skipped = 0
    fetched = 0
    total = None

    while True:
        params = {
            "organization": org,
            "languages": language,
            "ps": PAGE_SIZE,
            "p": page,
            "f": FIELDS,
        }

        data = api_request("rules/search", params, token)
        if total is None:
            total = data["total"]
        rules = data["rules"]
        fetched += len(rules)

        for rule in rules:
            key = rule.get("key", "unknown")
            safe_key = sanitize_filename(key.replace(":", "_"))
            filepath = output_dir / f"{safe_key}.md"

            if resume and filepath.exists():
                skipped += 1
                continue

            md_content = format_rule_as_markdown(rule)
            # Atomic write: write to temp file then rename
            tmp_path = filepath.with_suffix(".md.tmp")
            tmp_path.write_text(md_content, encoding="utf-8")
            tmp_path.rename(filepath)
            written += 1

        print(f"  Page {page}: {fetched}/{total} fetched, {written} written, {skipped} skipped")

        if fetched >= total:
            break
        page += 1
        time.sleep(delay)

    return written, skipped, total


def sanitize_filename(name):
    name = re.sub(r'[<>:"/\\|?*]', "_", name)
    name = re.sub(r"\s+", "_", name)
    name = name.strip("_.")
    return name[:200]


def format_rule_as_markdown(rule):
    key = rule.get("key", "unknown")
    name = rule.get("name", "Untitled")
    severity = rule.get("severity", "N/A")
    rule_type = rule.get("type", "N/A")
    status = rule.get("status", "N/A")
    lang_name = rule.get("langName", "N/A")
    scope = rule.get("scope", "N/A")
    repo = rule.get("repo", "N/A")
    is_template = rule.get("isTemplate", False)
    tags = rule.get("tags", []) + rule.get("sysTags", [])
    clean_code_attr = rule.get("cleanCodeAttribute", "N/A")
    clean_code_cat = rule.get("cleanCodeAttributeCategory", "N/A")
    impacts = rule.get("impacts", [])
    params = rule.get("params", [])
    security_standards = rule.get("securityStandards", {})

    lines = []
    lines.append(f"# {name}")
    lines.append("")
    lines.append(f"**Key:** `{key}`")
    lines.append(f"**Type:** {rule_type}")
    lines.append(f"**Severity:** {severity}")
    lines.append(f"**Status:** {status}")
    lines.append(f"**Language:** {lang_name}")
    lines.append(f"**Scope:** {scope}")
    lines.append(f"**Repository:** {repo}")
    if is_template:
        lines.append(f"**Template:** Yes")
    lines.append("")

    if clean_code_attr != "N/A":
        lines.append(f"**Clean Code Attribute:** {clean_code_attr} ({clean_code_cat})")
        lines.append("")

    if impacts:
        lines.append("## Impacts")
        lines.append("")
        for impact in impacts:
            lines.append(f"- **{impact.get('softwareQuality', 'N/A')}**: {impact.get('severity', 'N/A')}")
        lines.append("")

    if tags:
        lines.append(f"**Tags:** {', '.join(f'`{t}`' for t in sorted(set(tags)))}")
        lines.append("")

    if security_standards:
        lines.append("## Security Standards")
        lines.append("")
        for std, values in security_standards.items():
            if values:
                lines.append(f"- **{std}**: {', '.join(values)}")
        lines.append("")

    # Description sections (new format)
    desc_sections = rule.get("descriptionSections", [])
    if desc_sections:
        section_order = {"INTRODUCTION": 0, "ROOT_CAUSE": 1, "HOW_TO_FIX": 2, "RESOURCES": 3, "default": 4}
        desc_sections_sorted = sorted(desc_sections, key=lambda s: section_order.get(s.get("key", ""), 99))
        for section in desc_sections_sorted:
            section_key = section.get("key", "")
            content = section.get("content", "")
            context_obj = section.get("context", {})
            context_label = context_obj.get("displayName", "") if isinstance(context_obj, dict) else ""

            title_map = {
                "INTRODUCTION": "Description",
                "ROOT_CAUSE": "Why is this an issue?",
                "HOW_TO_FIX": "How to fix it",
                "RESOURCES": "Resources",
            }
            title = title_map.get(section_key, section_key.replace("_", " ").title())
            if context_label:
                title = f"{title} ({context_label})"

            lines.append(f"## {title}")
            lines.append("")
            lines.append(html_to_md(content))
            lines.append("")
    elif rule.get("htmlDesc"):
        lines.append("## Description")
        lines.append("")
        lines.append(html_to_md(rule["htmlDesc"]))
        lines.append("")
    elif rule.get("mdDesc"):
        lines.append("## Description")
        lines.append("")
        lines.append(rule["mdDesc"])
        lines.append("")

    if params:
        lines.append("## Parameters")
        lines.append("")
        for param in params:
            p_key = param.get("key", "")
            p_desc = param.get("htmlDesc", param.get("description", ""))
            p_default = param.get("defaultValue", "")
            p_type = param.get("type", "")
            lines.append(f"### `{p_key}`")
            if p_desc:
                lines.append(f"{html_to_md(p_desc)}")
            if p_type:
                lines.append(f"- **Type:** {p_type}")
            if p_default:
                lines.append(f"- **Default:** `{p_default}`")
            lines.append("")

    return "\n".join(lines)


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="Download SonarCloud rules for a language as Markdown files."
    )
    parser.add_argument(
        "--language", "-l",
        help="Language key (e.g. py, js, ts, java, go). Use --list-languages to see all."
    )
    parser.add_argument(
        "--org", "-o",
        default=os.environ.get("SONAR_ORGANIZATION", ""),
        help="SonarCloud organization key (or set SONAR_ORGANIZATION env var)"
    )
    parser.add_argument(
        "--token", "-t",
        default=os.environ.get("SONAR_TOKEN", os.environ.get("SC_TOKEN", "")),
        help="SonarCloud API token (or set SONAR_TOKEN / SC_TOKEN env var)"
    )
    parser.add_argument(
        "--output", "-d",
        default="rules",
        help="Output directory (default: ./rules/<language>)"
    )
    parser.add_argument(
        "--list-languages", action="store_true",
        help="List available language keys and exit"
    )
    parser.add_argument(
        "--full", "-f", action="store_true",
        help="Re-download all rules, overwriting existing files (default: resume/skip existing)"
    )
    parser.add_argument(
        "--delay",
        type=float, default=0.2,
        help="Delay in seconds between API page requests (default: 0.2)"
    )

    args = parser.parse_args()

    if not args.org:
        print("Error: Organization is required. Use --org or set SONAR_ORGANIZATION.", file=sys.stderr)
        print("  Example: python download_rules.py --org my-org --list-languages", file=sys.stderr)
        sys.exit(1)

    token = args.token or None

    if args.list_languages:
        list_languages(args.org, token)
        sys.exit(0)

    if not args.language:
        print("Error: --language is required. Use --list-languages to see available keys.", file=sys.stderr)
        sys.exit(1)

    lang_key, lang_name = resolve_language(args.language, args.org, token)
    if lang_key != args.language:
        print(f"  Resolved '{args.language}' -> '{lang_key}' ({lang_name})")

    output_dir = Path(args.output) / lang_key
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Downloading rules for '{lang_name}' ({lang_key}) from org '{args.org}'...")
    if not token:
        print("  Warning: No token provided. Rule descriptions may be empty.")
        print("  Set SONAR_TOKEN or use --token for full content.")
    if not args.full:
        print("  Resume mode: skipping existing files (use --full to re-download all).")
    print(f"  Delay between pages: {args.delay}s")
    print()

    written, skipped, total = fetch_and_write_rules(
        lang_key, args.org, output_dir,
        token=token, resume=not args.full, delay=args.delay,
    )

    print(f"\nDone! {written} written, {skipped} skipped, {total} total rules.")
    print(f"  Output: {output_dir}/")

    # Rebuild the index from all .md files on disk (includes previously resumed ones)
    all_files = sorted(output_dir.glob("*.md"))
    index_path = output_dir / "_INDEX.md"
    index_lines = [f"# SonarCloud Rules: {lang_name} ({lang_key})\n"]
    index_lines.append(f"Total: {len([f for f in all_files if f.name != '_INDEX.md'])} rules\n")
    index_lines.append("| Key | Name | Type | Severity |")
    index_lines.append("|-----|------|------|----------|")
    for fpath in all_files:
        if fpath.name == "_INDEX.md":
            continue
        # Parse key and name from the first two content lines
        first_lines = fpath.read_text(encoding="utf-8").splitlines()[:10]
        name = first_lines[0].lstrip("# ") if first_lines else fpath.stem
        key = ""
        severity = ""
        rtype = ""
        for line in first_lines:
            if line.startswith("**Key:**"):
                key = line.split("`")[1] if "`" in line else ""
            elif line.startswith("**Severity:**"):
                severity = line.split("**Severity:** ")[-1]
            elif line.startswith("**Type:**"):
                rtype = line.split("**Type:** ")[-1]
        index_lines.append(f"| [`{key}`]({fpath.name}) | {name} | {rtype} | {severity} |")

    index_path.write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    print(f"  Index written to {index_path}")


if __name__ == "__main__":
    main()
