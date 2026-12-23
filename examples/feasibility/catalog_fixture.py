"""Read the D021 and D025 Markdown examples for the two local feasibility checks.

Run check-project-knowledge.py or check-pilot.py from this directory with
Python and PyYAML. Both need the same logical mappings even though OKF and
FAK own different frontmatter fields. Keep this projection in sync with
docs/logical-data-model.md. This helper reads known files only, never
resolves links and does not implement discovery or full YAML conformance.
"""

import yaml


# Both fixture readers and the scratch writer use the same envelope names.
DOCUMENT_TYPES = {
    "x-fak-catalog-entry": "Catalog Entry",
    "x-fak-knowledge-base": "Knowledge Base",
    "x-fak-registry": "Knowledge Base Registry",
}


def read_document(path, extension):
    """Read a known Markdown envelope and return its logical FAK mapping.

    The caller identifies the expected role through its extension key.
    Invalid envelopes raise ValueError with the fixture path. Reading through
    the closing delimiter keeps Markdown prose out of the logical mapping.
    """
    with path.open(encoding="utf-8") as stream:
        if stream.readline() != "---\n":
            raise ValueError(f"{path}: missing opening delimiter")
        lines = []
        for line in stream:
            if line.rstrip("\n") == "---":
                break
            lines.append(line)
        else:
            # The loop ended at EOF without finding a closing delimiter.
            raise ValueError(f"{path}: unterminated frontmatter")

    header = yaml.safe_load("".join(lines))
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
