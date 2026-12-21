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
    base, asset = target.split("/")
    if not base.startswith("base.") or not asset.startswith("asset."):
        raise FixtureError("unexpected target form")
    return identity(base.removeprefix("base.")), identity(asset.removeprefix("asset."))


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
    for path in sorted(directory.glob("*.yml")):
        record = read_mapping(path)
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


def resolve(start, asset_id, allowed_root, registry=None, excluded=()):
    """Follow a relevant fixture record to its canonical representation.

    Return the canonical record and the relative path of the one local
    document actually opened, or None for an external URL. The visited key
    is (base UUID, asset UUID), NOT merely asset UUID: a healthy redirect
    intentionally preserves the asset UUID as it changes bases. No other
    knowledge document is opened while locating catalog records.
    """
    manifest_path = start
    requested = identity(asset_id)
    seen = set()
    while True:
        manifest, entries = records(manifest_path)
        base_id = identity(manifest["id"])
        key = (base_id, requested)
        if key in seen:
            raise FixtureError("cycle in qualified addresses")
        seen.add(key)
        if requested not in entries:
            raise FixtureError("asset not found")
        record, _ = entries[requested]
        role = record["role"]
        if role == "canonical":
            locator = record["source"]
            if urlparse(locator).scheme in ("http", "https"):
                # Preserve native source and selector, but do not perform
                # network access or claim source verification in the script.
                return record, None
            path = (manifest_path.parent / locator).resolve()
            if not path.is_relative_to(allowed_root) or not path.is_file():
                raise FixtureError("unavailable local source")
            # The known embedded fixtures use YAML frontmatter delimiters.
            text = path.read_text(encoding="utf-8")
            if not text.startswith("---\n"):
                raise FixtureError("missing concept frontmatter")
            frontmatter = yaml.safe_load(text.split("---\n", 2)[1])
            if identity(frontmatter["x-formula-asset-id"]) != requested:
                raise FixtureError("embedded UUID mismatch")
            return record, path.relative_to(allowed_root)
        if role not in ("reference", "redirect"):
            raise FixtureError("unsupported record role")
        target_base, target_asset = split_target(record["target"])
        if target_asset != requested:
            raise FixtureError("target asset UUID mismatch")
        # An explicitly excluded base is rejected before locating or loading
        # its manifest. This models scope, not real provider authorization.
        if target_base in excluded:
            raise FixtureError("target base excluded")
        manifest_path = find_base(manifest_path, target_base,
                                  record.get("base_location"), registry,
                                  allowed_root)


def write_mapping(path, value):
    """Create a synthetic test mapping in the temporary snapshot only."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(value, sort_keys=False), encoding="utf-8")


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
    ref, ref_path = next(pair for pair in second_entries.values() if pair[0]["role"] == "reference")
    external, _ = next(pair for pair in second_entries.values() if pair[0]["role"] == "canonical")
    asset = ref["id"]
    canonical, source = resolve(second, asset, root)
    assert canonical["id"] == asset and source == Path("docs/engineering/source-documentation.md")
    print("PASS registry-free reference: only selected project document opened")
    # Remove the direct hint in the scratch copy to prove registry discovery
    # independently (rather than accidentally testing the direct path twice).
    write_mapping(ref_path, {k: v for k, v in ref.items() if k != "base_location"})
    assert resolve(second, asset, root, registry)[1] == source
    print("PASS registry-assisted reference without direct hint")
    write_mapping(ref_path, ref)
    actual_external, disposition = resolve(second, external["id"], root)
    assert actual_external["selector"] == external["selector"] and disposition is None
    print("PASS native external record and selector preserved (external content unverified by script)")
    target_base, _ = split_target(ref["target"])
    expect_failure("excluded dependency", "target base excluded",
                   lambda: resolve(second, asset, root, excluded=(target_base,)))
    wrong = dict(ref, base_location="knowledge.yml")
    write_mapping(ref_path, wrong)
    expect_failure("wrong base locator", "base UUID mismatch",
                   lambda: resolve(second, asset, root))
    write_mapping(ref_path, dict(ref, base_location="absent/knowledge.yml"))
    expect_failure("unavailable base", "unavailable file",
                   lambda: resolve(second, asset, root))
    write_mapping(ref_path, ref)

    # Move the chosen real document and its canonical catalog record in the
    # temporary tree. This tests catalog resolution and UUID preservation;
    # a full native OKF move would also require checking document-relative links.
    _, project_entries = records(project)
    old_record, old_record_path = project_entries[identity(asset)]
    destination = fixture / "relocated"
    new_base_id = "relocated-feasibility.eced0865-0c96-4879-a9a7-e39654c6b07b"
    destination_manifest = destination / "knowledge.yml"
    write_mapping(destination_manifest, {
        "contract_version": "0.1-draft", "id": new_base_id,
        "title": "Temporary relocation", "description": "Scratch-only move.",
        "catalog": "catalog/"})
    new_record_path = destination / "catalog" / old_record_path.name
    original_document = root / source
    original_bytes = original_document.read_bytes()
    moved_document = destination / old_record["source"]
    moved_document.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(original_document, moved_document)
    write_mapping(new_record_path, old_record)
    redirect = {"id": asset, "role": "redirect",
                "target": f"base.{new_base_id}/asset.{asset}",
                "base_location": "examples/feasibility/relocated/knowledge.yml"}
    # Replacing the old canonical record, rather than copying it, removes the
    # competing canonical claim while preserving the old qualified address.
    write_mapping(old_record_path, redirect)
    new_canonical, new_source = resolve(second, asset, root)
    assert new_canonical["id"] == asset and (root / new_source).read_bytes() == original_bytes
    assert read_mapping(old_record_path)["role"] == "redirect"
    print("PASS relocated canonical record and document: old reference resolves, UUID and bytes preserved")

    # If the former base still includes the asset, a reference can preserve
    # both membership and the old address without a second record.
    membership = dict(redirect, role="reference", title=old_record["title"],
                      description=old_record["description"])
    write_mapping(old_record_path, membership)
    assert resolve(second, asset, root)[1] == new_source
    print("PASS retained membership preserves same source address")
    write_mapping(old_record_path, redirect)

    # Change only the redirect target in the scratch copy to exercise the
    # boundary failures. First a different asset ID; then a same-ID loop.
    write_mapping(old_record_path, dict(redirect, target=f"base.{new_base_id}/asset.{external['id']}"))
    expect_failure("wrong asset target", "target asset UUID mismatch",
                   lambda: resolve(second, asset, root))
    write_mapping(old_record_path, redirect)
    write_mapping(new_record_path, {"id": asset, "role": "redirect",
                                   "target": ref["target"],
                                   "base_location": "../../../knowledge.yml"})
    expect_failure("redirect cycle", "cycle in qualified addresses",
                   lambda: resolve(second, asset, root))
    write_mapping(new_record_path, old_record)
    # Same UUID, distinct filenames, ambiguous qualified address.
    write_mapping(destination / "catalog" / "duplicate.yml", old_record)
    expect_failure("duplicate record UUID", "ambiguous duplicate record UUID",
                   lambda: resolve(second, asset, root))
    (destination / "catalog" / "duplicate.yml").unlink()
    # A redirect and membership in the same base would also compete for
    # one qualified address. D015 now adopts this uniqueness rule; the
    # fixture demonstrates the failure but is not a production validator.
    write_mapping(project.parent / "catalog" / "ambiguous-membership.yml", membership)
    expect_failure("redirect plus membership", "ambiguous duplicate record UUID",
                   lambda: resolve(second, asset, root))


def main():
    """Copy only required local fixture artifacts into a TemporaryDirectory."""
    repo = Path(__file__).resolve().parents[2]
    with TemporaryDirectory(prefix="formula-feasibility-") as directory:
        root = Path(directory).resolve()
        # Copy the two actual base records and their native documents, plus
        # the small second base/registry. The upstream OKF validation of the
        # full documentation bundle is documented in the separate first pilot.
        for relative in ("knowledge.yml", "docs/01-foundations.md",
                         "docs/engineering/source-documentation.md"):
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(repo / relative, target)
        for relative in ("catalog", "examples/feasibility/catalog-only"):
            shutil.copytree(repo / relative, root / relative)
        target = root / "examples/feasibility/registry.yml"
        shutil.copy2(repo / "examples/feasibility/registry.yml", target)
        exercise(root)
    print("Completed fixture exercise; temporary mutations removed.")


if __name__ == "__main__":
    main()
