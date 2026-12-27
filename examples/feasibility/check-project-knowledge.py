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

from catalog_fixture import catalog_entries, read_document, read_entry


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
    # A revision has an independent OKF index. The managed release index
    # is checked separately as a document, outside these bundle roots.
    publication = root / "specification"
    release_source = publication / "README.md"
    revisions = sorted(p for p in (publication / "versions").iterdir() if (p / "SPEC.md").is_file())
    require(bool(revisions), "missing versioned specification source")
    require(not (publication / "index.md").exists(), "publication directory is not an enclosing OKF bundle")
    bundle_roots = (root / "docs", *revisions)
    concepts[release_source] = read_concept(release_source)
    require(bool(concepts[release_source]), "release index needs managed OKF frontmatter")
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
    catalog_concepts = {}
    revision_sources = {revision / "SPEC.md": [] for revision in revisions}
    release_entries = []
    # Each OKF source owns one UUID. A source path is not its identity;
    # record this mapping only for this bounded, local project inventory.
    for path, metadata in concepts.items():
        source_uuid = UUID(metadata["x-fak-source-id"].rsplit(".", 1)[1])
        require(source_uuid not in source_uuids, f"{path.name}: duplicate managed source UUID")
        source_uuids[source_uuid] = path

    # This inventory exercises recursive discovery of our ordinary local
    # layout, with fixture UUIDs rather than the full opaque ID grammar.
    for file in catalog_entries(catalog):
        record = read_entry(file)
        catalog_concepts[file] = record
        # The UUID is the immutable suffix of the unit ID. Source UUIDs
        # belong to a different entity and are independently generated.
        require("id" in record, f"{file.name}: missing required knowledge unit ID")
        unit_uuid = UUID(record["id"].rsplit(".", 1)[1])
        require(unit_uuid not in seen_ids, f"{file.name}: duplicate unit UUID")
        seen_ids.add(unit_uuid)
        entries_by_id[unit_uuid] = record
        if record["type"] == "reference":
            # The moved adopter guide is the project inventory's cross-base
            # reference. Verify the expected local base and canonical target
            # directly, without treating arbitrary references as trusted paths.
            adopter_path = root / "examples/adopter/knowledge.md"
            adopter_manifest = read_document(adopter_path, "x-fak-knowledge-base")
            require("source" not in record, f"{file.name}: reference has a source")
            require(record["target"] == {
                "address": f"base.{adopter_manifest['id']}/unit.{record['id']}",
                "base": {"location": "examples/adopter/knowledge.md"},
            }, f"{file.name}: wrong adopter reference target")
            destination = read_entry(adopter_path.parent / "catalog/adopting-and-composing-fak.md")
            require(destination["type"] == "canonical" and destination["id"] == record["id"],
                    f"{file.name}: missing canonical adopter guide")
            continue
        require(record["type"] == "canonical" and "target" not in record,
                f"{file.name}: invalid project canonical entry")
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
        if source in revision_sources:
            revision_sources[source].append(record)
        if source == release_source:
            release_entries.append(record)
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

    check_publication_series(release_entries, revision_sources)

    # The populated project fixture intentionally exercises optional fields.
    # Resolve advertised unit IDs through the existing catalog rather than
    # treating the source ID or filename as an implicit foreign key.
    for name, expected in (("home", "docs/knowledge-base-home.md"),
                           ("vocabulary", "docs/reference/metadata-vocabulary.md")):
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
    require(all(row.get("source", {}).get("location") != str(feedback_example.relative_to(root))
                for row in entries_by_id.values()), "unreviewed feedback was cataloged")
    print("PASS populated home, vocabulary, feedback, attribution, attributes and unmanaged source")

    # Inspect the operational registry after proving standalone discovery.
    # Compare the exact operational manifest set before opening destinations.
    # The synthetic federation base remains scoped to its exercise registry.
    registry_path = root / "registry.md"
    registry = read_document(registry_path, "x-fak-registry")
    locations = {"knowledge.md", "examples/adopter/knowledge.md"}
    tooling_location = (
        "https://raw.githubusercontent.com/NephosIntegration/"
        "Formula.Agentic.Knowledge.CLI.Conformance/refs/heads/main/knowledge.md"
    )
    require(len(registry["bases"]) == len(locations) + 1
            and {row["location"] for row in registry["bases"]} == locations | {tooling_location},
            "project registry must list the project, adopter and tooling bases")
    for advertised in registry["bases"]:
        # The offline check verifies the advertised descriptor against the
        # reviewed identity in docs/tooling/fak-conform.md. Resolving a remote
        # manifest is a separate, authorized verification step.
        if advertised["location"] == tooling_location:
            require(advertised["id"] == "fak-conform.e68de143-10b7-4853-93dc-9a1d87f08baa",
                    "project registry: unexpected fak-conform base identity")
            continue
        destination = read_document(root / advertised["location"], "x-fak-knowledge-base")
        require(advertised["id"] == destination["id"],
                f"project registry: base ID mismatch for {advertised['location']}")
    print("PASS local registry destinations and the recorded fak-conform descriptor")

    # Check copy and navigation conventions separately for each bundle.
    # The release index is managed but intentionally has no enclosing bundle.
    for bundle_root in bundle_roots:
        check_navigation(bundle_root, {path: metadata for path, metadata in concepts.items()
                                       if path.is_relative_to(bundle_root)})
    check_navigation(catalog, catalog_concepts)
    print(f"PASS {len(concepts)} embedded sources, {len(seen_ids)} distinct unit UUIDs, "
          f"{len(source_uuids)} source UUIDs, {unmanaged_count} unmanaged entries, shared source and matching native indexes")



def check_navigation(bundle, concepts):
    """Compare the project's simple index lines with the known concept set.

    This is a project editorial check. Navigation never determines FAK
    participation, and this routine is not a general OKF index parser.
    """
    root_index = (bundle / "index.md").read_text(encoding="utf-8")
    directories = set()
    for path, metadata in concepts.items():
        index = path.parent / "index.md"
        lines = index.read_text(encoding="utf-8").splitlines()
        wanted = f"* [{metadata['title']}]({path.name}) - {metadata['description']}"
        require(lines.count(wanted) == 1, f"{path}: missing or duplicate index entry")
        if path.parent != bundle:
            directories.add(path.parent)
    for directory in directories:
        # Name the file so GitHub opens the curated overview directly.
        relative = (directory / "index.md").relative_to(bundle).as_posix()
        require(len(re.findall(r"^\* .*\]\(" + re.escape(relative) + r"\)", root_index, re.M)) == 1,
                f"{bundle.name} index: missing or duplicate link to {relative}")


def check_publication_series(release_entries, revision_sources):
    """Check the project's local version-series metadata against whole units.

    The fixture's identifiers use UUID-shaped identity components, so strip
    the descriptor before comparing. Only this project's policy is exercised.
    An ordinary FAK catalog can omit all of the publication attributes.
    """
    def identity(identifier):
        """Extract the opaque suffix while ignoring its descriptive prefix."""
        return identifier.split(".", 1)[1]

    require(len(release_entries) == 1, "expected one managed release-index unit")
    release = release_entries[0]
    require("selection" not in release["source"], "release index must designate its whole source")
    release_key = identity(release["id"])
    attrs = release["attributes"]
    require("specification_version" not in attrs, "the index is not itself a version")
    current = identity(attrs["current_version"]["id"])

    whole_units = {}
    for source, records in revision_sources.items():
        whole = check_specification_units(source, records)
        key = identity(whole["id"])
        whole_units[key] = whole
        for record in records:
            attrs = record["attributes"]
            require(attrs["specification_version"] == source.parent.name,
                    f"{record['id']}: version metadata must match its source directory")
            require(identity(attrs["version_series"]["id"]) == release_key,
                    f"{record['id']}: points to the wrong version series")
            require("current_version" not in attrs, f"{record['id']}: current designation belongs on the index")
            if record is not whole:
                require("previous_version" not in attrs, f"{record['id']}: predecessor belongs on a complete revision")
    require(current in whole_units, "current_version must designate a complete cataloged revision")
    for key, record in whole_units.items():
        predecessor = record["attributes"].get("previous_version")
        if predecessor:
            other = identity(predecessor["id"])
            require(other != key and other in whole_units, "predecessor must name a different complete revision")
    if len(whole_units) == 1:
        require("previous_version" not in whole_units[current]["attributes"], "first revision has no predecessor")
    print(f"PASS release index designates a whole revision and {len(whole_units)} revision bundle(s) point to its series")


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
    print(f"PASS {source.parent.name} source shared by one whole unit and {len(selected)} selected units")
    return whole[0]


if __name__ == "__main__":
    check_project(Path(__file__).resolve().parents[2])
