#!/usr/bin/env python3
"""Check the adopted project knowledge inventory, not arbitrary Formula bases.

Run from the repo root with Python 3.12 and PyYAML installed:
    python examples/feasibility/check-project-knowledge.py

This read-only experiment complements the pinned native OKF tooling. It
checks the project's embedded canonical catalog, the matching concept
frontmatter, and the existing local OKF navigation indexes. It does not
implement production schema validation, generic source/reference resolution,
external provenance verification or governance. Use the federation exercise
for cross-base fixture behavior.
"""

from collections import Counter
from pathlib import Path
import re
from uuid import UUID

import yaml


def require(condition, explanation):
    """Fail with an actionable message, even under Python's optimization flag."""
    if not condition:
        raise ValueError(explanation)


def read_concept(path):
    """Return frontmatter for a Markdown concept, or None for a native file."""
    text = path.read_text(encoding="utf-8")
    if path.name == "index.md" or not text.startswith("---\n"):
        return None
    _, header, _ = text.split("---\n", 2)
    # Safe loading does not execute arbitrary Python objects; this exercise
    # does not implement duplicate-key detection or the full YAML contract.
    return yaml.safe_load(header)


def check_project(root):
    """Reconcile canonical records with the project concept set and indexes."""
    manifest = yaml.safe_load((root / "knowledge.yml").read_text(encoding="utf-8"))
    catalog = root / manifest["catalog"]
    concepts = {}
    for path in (root / "docs").rglob("*.md"):
        metadata = read_concept(path)
        if metadata and metadata.get("type"):
            concepts[path.resolve()] = metadata

    seen_ids = set()
    seen_sources = Counter()
    for file in sorted(catalog.glob("*.yml")):
        record = yaml.safe_load(file.read_text(encoding="utf-8"))
        require(record["role"] == "canonical", f"{file.name}: expected project canonical record")
        # The immutable suffix, not the readable prefix or record filename,
        # is the UUID. UUID() parses the suffix into a comparable value.
        asset_uuid = UUID(record["id"].rsplit(".", 1)[1])
        require(asset_uuid not in seen_ids, f"{file.name}: duplicate asset UUID")
        seen_ids.add(asset_uuid)
        source = (root / record["source"]).resolve()
        require(source in concepts, f"{file.name}: missing embedded concept")
        metadata = concepts[source]
        seen_sources[source] += 1
        for key, doc_key in (("id", "x-formula-asset-id"),
                             ("title", "title"), ("description", "description")):
            require(record[key] == metadata.get(doc_key), f"{file.name}: {key} projection mismatch")

    require(set(seen_sources) == set(concepts), "catalog and embedded concept sets differ")
    require(all(count == 1 for count in seen_sources.values()), "multiple records for one source")

    # The native OKF indexes are human-facing directory navigation, not a
    # competing Formula catalog. Check their simple Markdown link convention
    # here rather than inventing a general Markdown index parser.
    for source, metadata in concepts.items():
        index = source.parent / "index.md"
        lines = index.read_text(encoding="utf-8").splitlines()
        wanted = f"* [{metadata['title']}]({source.name}) - {metadata['description']}"
        require(lines.count(wanted) == 1, f"{source.relative_to(root)}: missing or duplicate index entry")
    # Check that the root index links each adopted child directory once.
    root_index = (root / "docs/index.md").read_text(encoding="utf-8")
    for directory in {source.parent for source in concepts if source.parent != root / "docs"}:
        relative = directory.relative_to(root / "docs").as_posix() + "/"
        require(len(re.findall(r"\]\(" + re.escape(relative) + r"\)", root_index)) == 1,
                f"root index: missing or duplicate directory {relative}")
    print(f"PASS {len(concepts)} embedded concepts, {len(seen_ids)} unique canonical UUIDs, matching catalog and indexes")


if __name__ == "__main__":
    check_project(Path(__file__).resolve().parents[2])
