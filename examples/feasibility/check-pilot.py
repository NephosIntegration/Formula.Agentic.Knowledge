#!/usr/bin/env python3
"""Exercise the local Formula feasibility fixtures; not a production validator.

Run from the repository root with Python 3.12 and PyYAML installed:
    python examples/feasibility/check-pilot.py

The script reads committed fixture files, then makes a temporary snapshot for
manual relocation and failure cases. It never changes the source repository,
downloads external content, or executes embedded knowledge. Assertions stop
the exercise on a failed expectation; explicit FixtureError exceptions model
known resolution limitations. These checks do not implement the complete
Formula grammar, a schema, safe duplicate-key handling, remote access or
governance. Python is used only for this experiment, not selected for production.
"""

from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlparse
import shutil
import uuid

import yaml

from catalog_fixture import read_entry


class FixtureError(Exception):
    """A deliberate, fixture-specific resolution failure."""


def read_mapping(path):
    """Read one known fixture YAML mapping; fail clearly if it is unavailable."""
    if not path.is_file():
        raise FixtureError(f"unavailable file: {path.name}")
    # SafeLoader does not construct arbitrary Python objects. This pilot does
    # not check duplicate YAML keys; that belongs to the eventual validator.
    with path.open(encoding="utf-8") as stream:
        value = yaml.safe_load(stream)
    if not isinstance(value, dict):
        raise FixtureError(f"expected a mapping: {path.name}")
    return value


def identity(identifier):
    """Extract the immutable UUID component of a known descriptor.UUID value."""
    return uuid.UUID(identifier.rsplit(".", 1)[1])


def split_target(target):
    """Parse the two-segment, base-qualified address used by these fixtures.

    Registry qualification, strict descriptor grammar and general parser
    diagnostics are intentionally outside this experiment.
    """
    base, unit = target.split("/")
    if not base.startswith("base.") or not unit.startswith("unit."):
        raise FixtureError("unexpected target form")
    return identity(base.removeprefix("base.")), identity(unit.removeprefix("unit."))


def records(manifest_path):
    """Load the flat pilot catalog relative to its own base manifest.

    Building an in-memory map is a convenience for these small fixtures,
    not a requirement to load all catalogs or a future performance design.
    A qualified address cannot distinguish two records for one UUID in the
    same base, so report that ambiguity rather than choose a record.
    """
    manifest = read_mapping(manifest_path)
    directory = manifest_path.parent / manifest["catalog"]
    if not directory.is_dir():
        raise FixtureError("missing catalog directory")
    result = {}
    for path in sorted(directory.glob("*.md")):
        record = read_entry(path)
        # Do not derive missing unit identity from a filename or target.
        # The same invariant applies to every entry type, including entries for unmanaged sources.
        if not record.get("id"):
            raise FixtureError("missing required unit ID")
        key = identity(record["id"])
        if key in result:
            raise FixtureError("ambiguous duplicate record UUID")
        result[key] = (record, path)
    return manifest, result


def find_base(current, expected, hint, registry, allowed_root):
    """Locate a target manifest in this local test, then verify its identity.

    Registry-first when explicitly supplied is a test convenience, not a
    finalized precedence rule. The direct hint anchors at the referencing
    manifest; registry entries anchor at the registry file.
    """
    if registry is not None:
        matches = [entry for entry in read_mapping(registry)["bases"]
                   if identity(entry["id"]) == expected]
        if len(matches) > 1:
            raise FixtureError("duplicate registry entry")
        candidate = (registry.parent / matches[0]["location"]) if matches else None
    else:
        candidate = None
    if candidate is None and hint:
        candidate = current.parent / hint
    if candidate is None:
        raise FixtureError("no base locator")
    candidate = candidate.resolve()
    if not candidate.is_relative_to(allowed_root):
        raise FixtureError("test boundary exceeded")
    if identity(read_mapping(candidate)["id"]) != expected:
        raise FixtureError("base UUID mismatch")
    return candidate


def resolve(start, unit_id, allowed_root, registry=None, excluded=()):
    """Follow a relevant fixture record to its canonical representation.

    Return the canonical record and the relative path of the one local
    document actually opened, or None for an external URL. The visited key
    is (base UUID, unit UUID), NOT merely unit UUID: a healthy redirect
    intentionally preserves the unit UUID as it changes bases. No other
    knowledge document is opened while locating catalog records.
    """
    manifest_path = start
    requested = identity(unit_id)
    seen = set()
    while True:
        manifest, entries = records(manifest_path)
        base_id = identity(manifest["id"])
        key = (base_id, requested)
        if key in seen:
            raise FixtureError("cycle in qualified addresses")
        seen.add(key)
        if requested not in entries:
            raise FixtureError("unit not found")
        record, _ = entries[requested]
        role = record["type"]
        if role == "canonical":
            relationship = record["source"]
            locator = relationship["location"]
            if "target" in record:
                raise FixtureError("contradictory canonical target")
            if relationship["type"] == "managed" and not relationship.get("id"):
                raise FixtureError("missing managed source ID")
            # Identity participation is independent of location. Check it
            # before returning an unverified external locator.
            if relationship["type"] not in ("managed", "unmanaged"):
                raise FixtureError("unknown source type")
            if relationship["type"] == "unmanaged" and "id" in relationship:
                raise FixtureError("unexpected unmanaged source ID")
            if urlparse(locator).scheme in ("http", "https"):
                # Preserve unmanaged source and selector, but do not perform
                # network access or claim source verification in the script.
                return record, None
            path = (manifest_path.parent / locator).resolve()
            if not path.is_relative_to(allowed_root) or not path.is_file():
                raise FixtureError("unavailable local source")
            if relationship["type"] == "unmanaged":
                return record, path.relative_to(allowed_root)
            # The known managed fixtures use YAML frontmatter delimiters.
            text = path.read_text(encoding="utf-8")
            if not text.startswith("---\n"):
                raise FixtureError("missing concept frontmatter")
            frontmatter = yaml.safe_load(text.split("---\n", 2)[1])
            # Compare source identity to the explicit relationship, not the
            # requested unit UUID. Unmanaged local files need no frontmatter.
            if not frontmatter.get("x-fak-source-id") or identity(frontmatter["x-fak-source-id"]) != identity(relationship["id"]):
                raise FixtureError("managed source UUID mismatch")
            return record, path.relative_to(allowed_root)
        if "source" in record:
            raise FixtureError("contradictory reference source")
        if role not in ("reference", "redirect"):
            raise FixtureError("unsupported record role")
        target_base, target_unit = split_target(record["target"]["address"])
        if target_unit != requested:
            raise FixtureError("target unit UUID mismatch")
        # An explicitly excluded base is rejected before locating or loading
        # its manifest. This models scope, not real provider authorization.
        if target_base in excluded:
            raise FixtureError("target base excluded")
        manifest_path = find_base(manifest_path, target_base,
                                  record["target"].get("base", {}).get("location"), registry,
                                  allowed_root)


def write_mapping(path, value):
    """Write a scratch manifest or rebuild a Markdown entry from a logical row.

    Use only on disposable fixtures. PyYAML rewrites formatting and this
    experiment carries only the envelope fields used by these tests.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix == ".md":
        # Rebuild only the scratch envelope. Keep the body separate so a
        # relocation test cannot mistake collection guidance for source text.
        body = path.read_text(encoding="utf-8").split("---\n", 2)[2] if path.exists() else ""
        entry = dict(value)
        header = {"type": "Catalog Entry"}
        for field in ("title", "description"):
            if field in entry:
                header[field] = entry.pop(field)
        header["x-fak-catalog-entry"] = entry
        text = "---\n" + yaml.safe_dump(header, sort_keys=False) + "---\n" + body
    else:
        # The manifest and registry remain standalone YAML mappings.
        text = yaml.safe_dump(value, sort_keys=False)
    path.write_text(text, encoding="utf-8")


def expect_failure(label, expected, action):
    """Require the specific anticipated failure, not an unrelated exception."""
    try:
        action()
    except FixtureError as error:
        assert expected in str(error), (label, str(error))
        print(f"PASS {label}: {error}")
    else:
        raise AssertionError(f"{label}: expected failure was not reported")


def exercise(root):
    """Run direct, registry and relocation scenarios against controlled copies."""
    fixture = root / "examples" / "feasibility"
    second = fixture / "catalog-only" / "knowledge.yml"
    registry = fixture / "registry.yml"
    project = root / "knowledge.yml"
    _, second_entries = records(second)
    assert not (second.parent / "docs").exists()
    ref, ref_path = next(pair for pair in second_entries.values() if pair[0]["type"] == "reference")
    external, _ = next(pair for pair in second_entries.values() if pair[0]["type"] == "canonical")
    unit = ref["id"]
    canonical, source = resolve(second, unit, root)
    assert canonical["id"] == unit and source == Path("docs/engineering/source-documentation.md")
    print("PASS registry-free reference: only selected project document opened")
    # Remove the direct hint in the scratch copy to prove registry discovery
    # independently (rather than accidentally testing the direct path twice).
    write_mapping(ref_path, dict(ref, target={"address": ref["target"]["address"]}))
    assert resolve(second, unit, root, registry)[1] == source
    print("PASS registry-assisted reference without direct hint")
    write_mapping(ref_path, ref)
    actual_external, disposition = resolve(second, external["id"], root)
    assert actual_external["source"]["selection"] == external["source"]["selection"] and disposition is None
    print("PASS unmanaged external record and selector preserved (external content unverified by script)")
    # An external identifier can be descriptive metadata, but copying the
    # unit ID into an unmanaged relationship cannot make it a managed source.
    external_path = second_entries[identity(external["id"])][1]
    invalid = dict(external["source"], id=external["id"])
    write_mapping(external_path, dict(external, source=invalid))
    expect_failure("unmanaged source ID", "unexpected unmanaged source ID",
                   lambda: resolve(second, external["id"], root))
    write_mapping(external_path, external)
    target_base, _ = split_target(ref["target"]["address"])
    expect_failure("excluded dependency", "target base excluded",
                   lambda: resolve(second, unit, root, excluded=(target_base,)))
    wrong = dict(ref, target=dict(ref["target"], base={"location": "knowledge.yml"}))
    write_mapping(ref_path, wrong)
    expect_failure("wrong base locator", "base UUID mismatch",
                   lambda: resolve(second, unit, root))
    write_mapping(ref_path, dict(ref, target=dict(ref["target"], base={"location": "absent/knowledge.yml"})))
    expect_failure("unavailable base", "unavailable file",
                   lambda: resolve(second, unit, root))
    write_mapping(ref_path, ref)

    # Exercise every entry type as a persisted fixture, rather than
    # asserting redirects only after creating them in a scratch copy.
    redirect, redirect_path = next(pair for pair in second_entries.values()
                                   if pair[0]["type"] == "redirect")
    target_entry, target_path = resolve(second, redirect["id"], root)
    assert target_entry["id"] == redirect["id"] and target_path == Path("docs/01-foundations.md")
    assert redirect["type"] not in ("canonical", "reference")  # no membership
    print("PASS persisted synthetic redirect preserves unit identity")
    for entry, path in (second_entries[identity(external["id"])],
                        (ref, ref_path), (redirect, redirect_path)):
        write_mapping(path, {k: v for k, v in entry.items() if k != "id"})
        expect_failure(f"{entry['type']} missing unit identity", "missing required unit ID",
                       lambda: records(second))
        write_mapping(path, entry)

    # A catalog-only base is valid without the optional advertisements;
    # this is only a fixture assertion, not full structural validation.
    minimal = read_mapping(second)
    assert not any(k in minimal for k in ("home", "vocabulary", "feedback", "attribution", "attributes"))
    assert records(second)[1]
    print("PASS minimal base omits optional advertisements")

    # The optional home and vocabulary point to catalog unit IDs, not
    # paths or source IDs. Use the same resolver as for an ordinary unit.
    project_manifest = read_mapping(project)
    for field, expected in (("home", "docs/knowledge-base-home.md"),
                            ("vocabulary", "docs/metadata-vocabulary.md")):
        requested = project_manifest[field]["id"]
        resolved, actual_path = resolve(project, requested, root)
        assert resolved["id"] == requested and actual_path == Path(expected)
        print(f"PASS advertised {field} resolves through the catalog")
        # A syntactically valid but absent unit is not silently replaced by
        # another record, even if the manifest's other fields are valid.
        absent = "absent-unit.00000000-0000-4000-8000-000000000001"
        changed = dict(project_manifest, **{field: {"id": absent}})
        write_mapping(project, changed)
        expect_failure(f"unresolved advertised {field}", "unit not found",
                       lambda: resolve(project, read_mapping(project)[field]["id"], root))
        write_mapping(project, project_manifest)

    # Move the chosen real document and its canonical catalog record in the
    # temporary tree. This tests catalog resolution and UUID preservation;
    # a full native OKF move would also require checking document-relative links.
    _, project_entries = records(project)
    # The dogfood foundations file is used by two independently adopted
    # principles and a whole-source entry; the selections are carried as text.
    selected = [(entry, path) for entry, path in project_entries.values()
                if entry.get("source", {}).get("type") == "managed" and entry["source"].get("selection")]
    assert len(selected) >= 2
    first, first_path = selected[0]
    other, _ = selected[1]
    assert first["id"] != other["id"]
    assert first["source"]["id"] == other["source"]["id"]
    assert first["source"]["selection"] != other["source"]["selection"]
    assert resolve(project, first["id"], root)[1] == resolve(project, other["id"], root)[1]
    print("PASS distinct selected units share a managed source (selection meaning not verified)")

    bad_id = dict(first, source=dict(first["source"], id=first["id"]))
    write_mapping(first_path, bad_id)
    expect_failure("wrong source identity", "managed source UUID mismatch",
                   lambda: resolve(project, first["id"], root))
    missing_id = dict(first, source={k: v for k, v in first["source"].items() if k != "id"})
    write_mapping(first_path, missing_id)
    expect_failure("missing explicit source identity", "missing managed source ID",
                   lambda: resolve(project, first["id"], root))
    write_mapping(first_path, first)

    # Move the shared document once; every affected canonical entry must
    # update its locator. No unit ID, source ID or selector changes.
    shared_location = first["source"]["location"]
    shared_path = root / shared_location
    moved_shared = shared_path.with_name("moved-foundations.md")
    shared_path.rename(moved_shared)
    affected = [(entry, path) for entry, path in project_entries.values()
                if entry.get("source", {}).get("location") == shared_location]
    expect_failure("stale shared locator", "unavailable local source",
                   lambda: resolve(project, first["id"], root))
    for entry, path in affected:
        relocated = dict(entry, source=dict(entry["source"], location=str(moved_shared.relative_to(root))))
        write_mapping(path, relocated)
        actual, actual_path = resolve(project, entry["id"], root)
        assert actual["source"]["id"] == entry["source"]["id"]
        assert actual["id"] == entry["id"] and actual_path == moved_shared.relative_to(root)
    print("PASS shared source relocation preserves all affected unit and source UUIDs")
    # Restore the temporary inputs before independent cross-base checks.
    moved_shared.rename(shared_path)
    for entry, path in affected:
        write_mapping(path, entry)

    old_record, old_record_path = project_entries[identity(unit)]
    destination = fixture / "relocated"
    new_base_id = "relocated-feasibility.eced0865-0c96-4879-a9a7-e39654c6b07b"
    destination_manifest = destination / "knowledge.yml"
    write_mapping(destination_manifest, {
        "contract_version": "0.2-draft", "id": new_base_id,
        "title": "Temporary relocation", "description": "Scratch-only move.",
        "catalog": "catalog/"})
    new_record_path = destination / "catalog" / old_record_path.name
    original_document = root / source
    original_bytes = original_document.read_bytes()
    moved_document = destination / old_record["source"]["location"]
    moved_document.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(original_document, moved_document)
    write_mapping(new_record_path, old_record)
    redirect = {"id": unit, "type": "redirect",
                "target": {"address": f"base.{new_base_id}/unit.{unit}",
                           "base": {"location": "examples/feasibility/relocated/knowledge.yml"}}}
    # Replacing the old canonical record, rather than copying it, removes the
    # competing canonical claim while preserving the old qualified address.
    write_mapping(old_record_path, redirect)
    new_canonical, new_source = resolve(second, unit, root)
    assert new_canonical["id"] == unit and (root / new_source).read_bytes() == original_bytes
    assert read_entry(old_record_path)["type"] == "redirect"
    print("PASS relocated canonical record and document: old reference resolves, UUID and bytes preserved")

    # If the former base still includes the unit, a reference can preserve
    # both membership and the old address without a second record.
    membership = dict(redirect, type="reference", title=old_record["title"],
                      description=old_record["description"])
    write_mapping(old_record_path, membership)
    assert resolve(second, unit, root)[1] == new_source
    print("PASS retained membership preserves same source address")
    write_mapping(old_record_path, redirect)

    # Change only the redirect target in the scratch copy to exercise the
    # boundary failures. First a different unit ID; then a same-ID loop.
    write_mapping(old_record_path, dict(redirect, target=dict(redirect["target"], address=f"base.{new_base_id}/unit.{external['id']}")))
    expect_failure("wrong unit target", "target unit UUID mismatch",
                   lambda: resolve(second, unit, root))
    write_mapping(old_record_path, redirect)
    write_mapping(new_record_path, {"id": unit, "type": "redirect",
                                   "target": {"address": ref["target"]["address"],
                                              "base": {"location": "../../../knowledge.yml"}}})
    expect_failure("redirect cycle", "cycle in qualified addresses",
                   lambda: resolve(second, unit, root))
    write_mapping(new_record_path, old_record)
    # Same UUID, distinct filenames, ambiguous qualified address.
    write_mapping(destination / "catalog" / "duplicate.md", old_record)
    expect_failure("duplicate record UUID", "ambiguous duplicate record UUID",
                   lambda: resolve(second, unit, root))
    (destination / "catalog" / "duplicate.md").unlink()
    # A redirect and membership in the same base would also compete for
    # one qualified address. D015 now adopts this uniqueness rule; the
    # fixture demonstrates the failure but is not a production validator.
    write_mapping(project.parent / "catalog" / "ambiguous-membership.md", membership)
    expect_failure("redirect plus membership", "ambiguous duplicate record UUID",
                   lambda: resolve(second, unit, root))


def main():
    """Copy only required local fixture artifacts into a TemporaryDirectory."""
    repo = Path(__file__).resolve().parents[2]
    with TemporaryDirectory(prefix="formula-feasibility-") as directory:
        root = Path(directory).resolve()
        # Copy the actual base manifest, catalog and document tree, plus
        # the small second base/registry. The resolver reads only the selected
        # concept content; copying the full contiguous tree keeps all catalog
        # locators valid as the project adopts additional documents.
        for relative in ("knowledge.yml",):
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(repo / relative, target)
        for relative in ("catalog", "docs", "examples/feasibility/catalog-only"):
            shutil.copytree(repo / relative, root / relative)
        target = root / "examples/feasibility/registry.yml"
        shutil.copy2(repo / "examples/feasibility/registry.yml", target)
        exercise(root)
    print("Completed fixture exercise; temporary mutations removed.")


if __name__ == "__main__":
    main()
