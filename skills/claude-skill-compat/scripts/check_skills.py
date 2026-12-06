"""Inspect direct child skill directories without executing their contents."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

import yaml


def inspect(folder):
    row = {"folder": folder.name, "name": None, "issues": [], "tool_markers": []}
    try:
        text = (folder / "SKILL.md").read_text(encoding="utf-8-sig")
        lines = text.splitlines()
        if not lines or lines[0].strip() != "---":
            raise ValueError("Missing frontmatter opening delimiter")
        end = next((i for i in range(1, len(lines)) if lines[i] == "---"), None)
        if end is None:
            raise ValueError("Missing frontmatter closing delimiter")
        fields = yaml.safe_load("\n".join(lines[1:end]))
        if not isinstance(fields, dict):
            raise ValueError("Expected a YAML mapping")
        for key in ("name", "description"):
            value = fields.get(key)
            if not isinstance(value, str) or not value.strip():
                row["issues"].append(f"Missing or empty {key}")
            elif key == "name":
                row["name"] = value.strip()
        row["tool_markers"] = sorted(set(re.findall(r"\b(?:WebFetch|WebSearch|TodoWrite|AskUserQuestion)\b", text)))
    except FileNotFoundError:
        row["issues"].append("Missing SKILL.md or unavailable link target")
    except (OSError, UnicodeError, ValueError, yaml.YAMLError) as error:
        row["issues"].append(type(error).__name__ + " while reading manifest")
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    root = parser.parse_args().root
    if not root.is_dir():
        parser.error("Expected a directory containing skill folders")
    rows = [inspect(f) for f in sorted(root.iterdir()) if not f.name.startswith(".") and (f.is_dir() or f.is_symlink())]
    counts = Counter(row["name"] for row in rows if row["name"])
    for row in rows:
        if counts[row["name"]] > 1:
            row["issues"].append("Duplicate skill name")
    print(json.dumps(rows, indent=2))
    return int(any(row["issues"] for row in rows))


if __name__ == "__main__":
    raise SystemExit(main())
