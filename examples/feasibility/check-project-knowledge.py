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

from catalog_fixture import read_document, read_entry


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
    manifest_path = root / "knowledge.md"
    manifest = read_document(manifest_path, "x-fak-knowledge-base")
    catalog = root / manifest["catalog"]
    concepts = {}
    # The repository adopts concepts from two independent OKF scopes. Keep
    # their roots explicit so the repository itself is never treated as one
    # bundle and only their native indexes govern their navigation.
    bundle_roots = (root / "docs", root / "specification")
    for bundle_root in bundle_roots:
        for path in bundle_root.rglob("*.md"):
            metadata = read_concept(path)
            if metadata and metadata.get("type"):
                concepts[path.resolve()] = metadata

    seen_ids = set()
    seen_sources = Counter()
    source_uuids = {}
    entries_by_id = {}
    unmanaged_count = 0
    specification_entries = []
    # Each OKF source owns one UUID. A source path is not its identity;
    # record this mapping only for this bounded, local project inventory.
    for path, metadata in concepts.items():
        source_uuid = UUID(metadata["x-fak-source-id"].rsplit(".", 1)[1])
        require(source_uuid not in source_uuids, f"{path.name}: duplicate managed source UUID")
        source_uuids[source_uuid] = path

    # These pilots exercise known flat fixtures. They do not test the full
    # recursive discovery contract or opaque identifier comparison.
    for file in sorted(catalog.glob("*.md")):
        record = read_entry(file)
        require(record["type"] == "canonical", f"{file.name}: expected project canonical entry")
        require("target" not in record, f"{file.name}: canonical entry has a target")
        # The UUID is the immutable suffix of the unit ID. Source UUIDs
        # belong to a different entity and are independently generated.
        require("id" in record, f"{file.name}: missing required knowledge unit ID")
        unit_uuid = UUID(record["id"].rsplit(".", 1)[1])
        require(unit_uuid not in seen_ids, f"{file.name}: duplicate unit UUID")
        seen_ids.add(unit_uuid)
        entries_by_id[unit_uuid] = record
        relationship = record.get("source")
        require(isinstance(relationship, dict) and relationship.get("type") in ("managed", "unmanaged"),
                f"{file.name}: expected a managed or unmanaged source relationship")
        # Unmanaged sources participate through the unit ID and locator, not a
        # fabricated Formula source ID. Do not fetch external content here.
        if relationship["type"] == "unmanaged":
            require("id" not in relationship and relationship.get("location"),
                    f"{file.name}: invalid unmanaged fixture relationship")
            unmanaged_count += 1
            continue
        require("id" in relationship, f"{file.name}: missing managed source ID")
        source_uuid = UUID(relationship["id"].rsplit(".", 1)[1])
        source = (root / relationship["location"]).resolve()
        require(source in concepts, f"{file.name}: missing embedded source")
        require(source_uuids.get(source_uuid) == source, f"{file.name}: source UUID mismatch")
        metadata = concepts[source]
        seen_sources[source] += 1
        if source == root / "specification" / "SPEC.md":
            specification_entries.append(record)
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

    check_specification_units(root / "specification" / "SPEC.md", specification_entries)

    # The populated project fixture intentionally exercises optional fields.
    # Resolve advertised unit IDs through the existing catalog rather than
    # treating the source ID or filename as an implicit foreign key.
    for name, expected in (("home", "docs/knowledge-base-home.md"),
                           ("vocabulary", "docs/metadata-vocabulary.md")):
        relationship = manifest[name]
        key = UUID(relationship["id"].rsplit(".", 1)[1])
        require(key in entries_by_id, f"manifest {name}: unknown unit UUID")
        require(entries_by_id[key]["source"]["location"] == expected,
                f"manifest {name}: wrong project fixture document")
    feedback = manifest["feedback"]
    require(feedback["location"] == "https://github.com/NephosIntegration/Formula.Agentic.Knowledge/issues"
            and bool(feedback["guidance"].strip()), "missing project feedback advertisement")
    require(bool(manifest["attribution"]["organization"]) and bool(manifest["attributes"]),
            "missing descriptive project attribution/attributes")
    require(unmanaged_count > 0, "missing unmanaged project example")
    feedback_example = root / "examples/feasibility/feedback-example.md"
    require(feedback_example.is_file(), "missing unreviewed feedback fixture")
    # Ensure the example is not adopted by this catalog. This does not
    # establish that a real agent will ignore a malicious issue or passage.
    require(all(row["source"]["location"] != str(feedback_example.relative_to(root))
                for row in entries_by_id.values()), "unreviewed feedback was cataloged")
    print("PASS populated home, vocabulary, feedback, attribution, attributes and unmanaged source")

    # Inspect the operational registry after proving standalone discovery.
    # The one-entry assertion protects against accidentally advertising the
    # synthetic federation base outside its experiment.
    registry_path = root / "registry.md"
    registry = read_document(registry_path, "x-fak-registry")
    require(len(registry["bases"]) == 1, "project registry must list only the project base")
    advertised = registry["bases"][0]
    require((registry_path.parent / advertised["location"]).resolve() == manifest_path.resolve(),
            "project registry: locator does not name the project manifest")
    require(UUID(advertised["id"].rsplit(".", 1)[1]) == UUID(manifest["id"].rsplit(".", 1)[1]),
            "project registry: advertised base UUID mismatch")
    print("PASS project registry locates only the actual project base")

    # The native OKF indexes are human-facing directory navigation, not a
    # competing Formula catalog. Check their simple Markdown link convention
    # here rather than inventing a general Markdown index parser.
    for source, metadata in concepts.items():
        index = source.parent / "index.md"
        lines = index.read_text(encoding="utf-8").splitlines()
        wanted = f"* [{metadata['title']}]({source.name}) - {metadata['description']}"
        require(lines.count(wanted) == 1, f"{source.relative_to(root)}: missing or duplicate index entry")
    # Check child directory navigation only from its own bundle root. A
    # specification-bundle directory is not a child of the docs bundle.
    for bundle_root in bundle_roots:
        root_index = (bundle_root / "index.md").read_text(encoding="utf-8")
        children = {source.parent for source in concepts
                    if source.is_relative_to(bundle_root) and source.parent != bundle_root}
        for directory in children:
            relative = directory.relative_to(bundle_root).as_posix() + "/"
            require(len(re.findall(r"\]\(" + re.escape(relative) + r"\)", root_index)) == 1,
                    f"{bundle_root.name} index: missing or duplicate directory {relative}")
    print(f"PASS {len(concepts)} embedded sources, {len(seen_ids)} distinct unit UUIDs, "
          f"{len(source_uuids)} source UUIDs, {unmanaged_count} unmanaged entries, shared source and matching native indexes")


def check_specification_units(source, records):
    """Verify the adopted whole specification and its heading-based selections.

    The project catalog uses a small, explicit Heading convention for this
    source. Check headings in the known Markdown file and distinct discovery
    summaries. FAK itself does not require a heading selector or interpreter.
    """
    text = source.read_text(encoding="utf-8")
    headings = set(re.findall(r"^## (.+)$", text, re.MULTILINE))
    whole = [record for record in records if "selection" not in record["source"]]
    selected = [record for record in records if "selection" in record["source"]]
    require(len(whole) == 1 and len(selected) >= 2,
            "specification needs one whole unit and several selected units")
    selections = set()
    descriptions = {whole[0]["description"]}
    for record in selected:
        selection = record["source"]["selection"]
        # partition keeps the prefix and returns the literal heading after it.
        prefix, separator, heading = selection.partition(": ")
        require(prefix == "Heading" and separator and heading in headings,
                f"{record['id']}: missing specification heading")
        require(heading not in selections, f"{record['id']}: duplicate selected heading")
        require(record["description"] not in descriptions,
                f"{record['id']}: expected distinct collection discovery description")
        selections.add(heading)
        descriptions.add(record["description"])
    print(f"PASS specification source shared by one whole unit and {len(selected)} selected units")


if __name__ == "__main__":
    check_project(Path(__file__).resolve().parents[2])
