#!/usr/bin/env python3
"""
Validates the YAML front matter of risk, mitigation and use case pages for
mistakes that still parse as YAML, but can silently drop data:

  Swallowed keys  A missing newline before a key leaves it inside the comment
                  of the entry above, so the key disappears and its entries
                  join the previous list:

                    - ico-ai-data-protection-toolkit # Data leakagerelated_risks:
                    - ri-2

  Duplicate keys  YAML keeps only the last value of a repeated key.

  Relationships   Entries of 'related_risks', 'related_mitigations' and
                  'mitigates' must be the ID of an existing page of the right
                  kind (see CONVENTIONS.md). A page must not list itself.

Whether the '*_references' entries exist in docs/_data/references/ is not
checked here.

Files that do not conform cause the script to exit with a non-zero status,
making it suitable for use as a pre-commit hook or CI step.

Usage:
    python scripts/validate-front-matter.py
    python scripts/validate-front-matter.py docs/_risks/ri-10_prompt-injection.md
"""

import glob
import os
import re
import sys

import yaml

DOCS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs",
)
FOLDERS = ["_risks", "_mitigations", "_usecases"]

# Relationship field -> ID prefix of the pages it links to
RELATIONSHIPS = {
    "related_risks": "ri",
    "related_mitigations": "mi",
    "mitigates": "ri",
}

FRONT_MATTER = re.compile(r"\A---[ \t]*\n(.*?\n)---[ \t]*(?:\n|\Z)", re.DOTALL)
PAGE_ID = re.compile(r"(?:ri|mi|uc)-\d+")

REFERENCE_FIELDS = [
    os.path.basename(path)[:-len(".yml")] + "_references"
    for path in glob.glob(os.path.join(DOCS_DIR, "_data", "references", "*.yml"))
]

# A list entry whose comment ends with the name of a list field. The name may
# run straight on from the comment text, so no word boundary is required.
SWALLOWED_KEY = re.compile(
    r"^\s*-\s.*\s#.*?("
    + "|".join(re.escape(field) for field in [*RELATIONSHIPS, *REFERENCE_FIELDS])
    + r"):\s*$"
)


class UniqueKeyLoader(yaml.SafeLoader):
    """A SafeLoader that rejects repeated keys instead of keeping the last."""

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            if not isinstance(key_node, yaml.ScalarNode):
                continue
            key = key_node.value
            if key in seen:
                raise yaml.constructor.ConstructorError(
                    None, None, f"duplicate key '{key}'", key_node.start_mark,
                )
            seen.add(key)
        return super().construct_mapping(node, deep)


def page_id(path):
    match = PAGE_ID.match(os.path.basename(path))
    return match.group() if match else None


def all_pages():
    """Every page with an ID, which leaves out uc-index.md."""
    return sorted(
        path
        for folder in FOLDERS
        for path in glob.glob(os.path.join(DOCS_DIR, folder, "*.md"))
        if page_id(path)
    )


def validate_file(path, known_ids):
    with open(path, encoding="utf-8") as f:
        match = FRONT_MATTER.match(f.read())
    if not match:
        return ["No YAML front matter found"]
    text = match.group(1)

    errors = []

    # Front matter starts on line 2 of the file, after the opening '---'
    for number, line in enumerate(text.splitlines(), start=2):
        swallowed = SWALLOWED_KEY.match(line)
        if swallowed:
            errors.append(
                f"line {number}: '{swallowed.group(1)}:' is inside a comment; "
                "add a newline before it"
            )

    try:
        # The blank line stands in for the '---', so line numbers match the file
        data = yaml.load("\n" + text, Loader=UniqueKeyLoader)
    except yaml.YAMLError as exc:
        return errors + [f"YAML parse error: {exc}"]

    if not isinstance(data, dict):
        return errors + ["Front matter must be a YAML mapping"]

    for field, entries in data.items():
        is_relationship = field in RELATIONSHIPS
        if not is_relationship and not str(field).endswith("_references"):
            continue
        if entries is None:
            continue
        if not isinstance(entries, list):
            errors.append(f"'{field}' must be a list")
            continue

        for entry in entries:
            if isinstance(entry, (dict, list)):
                errors.append(f"{field}: '{entry}' must be a single key")
            elif is_relationship:
                prefix = RELATIONSHIPS[field]
                if not str(entry).startswith(f"{prefix}-"):
                    errors.append(f"{field}: '{entry}' is not a '{prefix}-' ID")
                elif entry not in known_ids:
                    errors.append(f"{field}: '{entry}' does not exist")
                elif entry == page_id(path):
                    errors.append(f"{field}: '{entry}' is this page")
            elif PAGE_ID.fullmatch(str(entry)):
                errors.append(
                    f"{field}: '{entry}' is a page ID, not a reference; "
                    "is a key missing above it?"
                )

    return errors


def main(paths=None):
    pages = all_pages()
    known_ids = {page_id(path) for path in pages}
    files = [p for p in paths if p.endswith(".md") and page_id(p)] if paths else pages

    if not files:
        print("No pages found.")
        sys.exit(0)

    total_errors = 0
    for path in files:
        errors = validate_file(path, known_ids)
        if errors:
            print(f"\n{path}")
            for error in errors:
                print(f"  ERROR: {error}")
            total_errors += len(errors)
        else:
            print(f"  OK  {path}")

    if total_errors:
        print(f"\n{total_errors} error(s) found.")
        sys.exit(1)
    else:
        print(f"\n{len(files)} file(s) valid.")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
