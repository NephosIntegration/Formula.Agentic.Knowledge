"""Read the D021 and D025 Markdown examples for the two local feasibility checks.

Run check-project-knowledge.py or check-pilot.py from this directory with
Python and PyYAML. Both need the same logical mappings even though OKF and
FAK own different frontmatter fields. Keep this projection in sync with
docs/architecture/logical-data-model.md. Enumeration is limited to the
trusted local fixture directories. This helper never resolves links and is
not a general catalog discovery or YAML conformance implementation.
"""

import os
from pathlib import Path

import yaml


# Both fixture readers and the scratch writer use the same envelope names.
DOCUMENT_TYPES = {
    "x-fak-catalog-entry": "Catalog Entry",
    "x-fak-knowledge-base": "Knowledge Base",
    "x-fak-registry": "Knowledge Base Registry",
}


def catalog_entries(directory):
    """Yield marked Markdown candidates below an explicitly declared fixture root.

    Walking ordinary directories lets the project exercise recursive layout.
    Prune filesystem indirection and dot-prefixed subtrees before descent.
    The fixture reader opens local files only and makes no claims about
    authorization, incomplete inspection or full spec-level discovery.
    """
    for folder, subdirectories, filenames in os.walk(directory, followlinks=False):
        parent = Path(folder)
        subdirectories[:] = sorted(
            name for name in subdirectories
            if not name.startswith(".")
            and not (parent / name).is_symlink()
            and not (parent / name).is_junction()
        )
        for name in sorted(filenames):
            path = parent / name
            if (name.startswith(".") or path.suffix != ".md"
                    or name in {"index.md", "log.md"} or path.is_symlink()):
                continue
            # The pinned OKF delimiter ends the header. The Markdown body
            # can mention the extension without making the file participate.
            header = read_header(path)
            if isinstance(header, dict) and "x-fak-catalog-entry" in header:
                yield path


def read_header(path):
    """Read a local fixture's YAML mapping; plain Markdown has no header."""
    with path.open(encoding="utf-8") as stream:
        if stream.readline() != "---\n":
            return None
        lines = []
        for line in stream:
            if line.rstrip("\n") == "---":
                return yaml.safe_load("".join(lines))
            lines.append(line)
    raise ValueError(f"{path}: unterminated frontmatter")


def read_document(path, extension):
    """Read a known Markdown envelope and return its logical FAK mapping.

    The caller identifies the expected role through its extension key.
    Invalid envelopes raise ValueError with the fixture path. Reading through
    the closing delimiter keeps Markdown prose out of the logical mapping.
    """
    header = read_header(path)
    if not isinstance(header, dict) or header.get("type") != DOCUMENT_TYPES[extension]:
        raise ValueError(f"{path}: expected an OKF {DOCUMENT_TYPES[extension]}")
    entry = header.get(extension)
    if not isinstance(entry, dict) or "x-fak-source-id" in header:
        raise ValueError(f"{path}: expected {extension} mapping without a source identity")

    # Never choose between competing discovery labels. A redirect can
    # legitimately omit both, so copy only fields present in the header.
    record = dict(entry)
    for key in ("title", "description"):
        if key in record:
            raise ValueError(f"{path}: {key} belongs in OKF frontmatter")
        if key in header:
            record[key] = header[key]
        elif (
            extension == "x-fak-catalog-entry" and record.get("type") in ("canonical", "reference")
            or extension == "x-fak-knowledge-base"
            or extension == "x-fak-registry" and key == "title"
        ):
            raise ValueError(f"{path}: missing {key}")
    return record


def read_entry(path):
    """Read a known catalog entry, leaving relationship checks to the pilot."""
    return read_document(path, "x-fak-catalog-entry")
