#!/usr/bin/env python3
"""Check the adopted project knowledge inventory, not arbitrary Formula bases.

Run from the repo root with Python 3.12 and PyYAML installed:
    python examples/feasibility/check-project-knowledge.py

This read-only experiment complements the pinned native OKF tooling. It
checks independent unit and managed source identities, the matching concept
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
    source_uuids = {}
    # Each OKF source owns one UUID. A source path is not its identity;
    # record this mapping only for this bounded, local project inventory.
    for path, metadata in concepts.items():
        source_uuid = UUID(metadata["x-formula-source-id"].rsplit(".", 1)[1])
        require(source_uuid not in source_uuids, f"{path.name}: duplicate managed source UUID")
        source_uuids[source_uuid] = path

    for file in sorted(catalog.glob("*.yml")):
        record = yaml.safe_load(file.read_text(encoding="utf-8"))
        require(record["type"] == "canonical", f"{file.name}: expected project canonical entry")
        require("target" not in record, f"{file.name}: canonical entry has a target")
        # The UUID is the immutable suffix of the unit ID. Source UUIDs
        # belong to a different entity and are independently generated.
        unit_uuid = UUID(record["id"].rsplit(".", 1)[1])
        require(unit_uuid not in seen_ids, f"{file.name}: duplicate unit UUID")
        seen_ids.add(unit_uuid)
        relationship = record.get("source")
        require(isinstance(relationship, dict) and relationship.get("type") == "managed",
                f"{file.name}: expected a managed source relationship")
        require("id" in relationship, f"{file.name}: missing managed source ID")
        source_uuid = UUID(relationship["id"].rsplit(".", 1)[1])
        source = (root / relationship["location"]).resolve()
        require(source in concepts, f"{file.name}: missing embedded source")
        require(source_uuids.get(source_uuid) == source, f"{file.name}: source UUID mismatch")
        metadata = concepts[source]
        seen_sources[source] += 1
        # Project-local convention: whole-source discovery fields are literal
        # projections. Selected entries intentionally use their own summaries.
        # This is not a general equality rule for catalog titles/descriptions.
        if "selection" in relationship:
            require(isinstance(relationship["selection"], str) and relationship["selection"].strip(),
                    f"{file.name}: selection must be nonempty text")
        else:
            for key in ("title", "description"):
                require(record[key] == metadata.get(key), f"{file.name}: {key} projection mismatch")

    require(set(seen_sources) == set(concepts), "catalog and embedded source sets differ")
    require(not (seen_ids & set(source_uuids)), "pilot unit/source UUIDs must be independent")
    require(any(count > 1 for count in seen_sources.values()), "missing shared-source example")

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
    print(f"PASS {len(concepts)} embedded sources, {len(seen_ids)} distinct unit UUIDs, "
          f"{len(source_uuids)} source UUIDs, shared source and matching native indexes")


if __name__ == "__main__":
    check_project(Path(__file__).resolve().parents[2])
