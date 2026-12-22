"""Read the D025 Markdown examples for the two local feasibility checks.

Run check-project-knowledge.py or check-pilot.py from this directory with
Python and PyYAML. Both need the same logical record even though OKF and
FAK own different frontmatter fields. Keep this projection in sync with
docs/logical-data-model.md. This helper reads known files only, never
resolves links and does not implement discovery or full YAML conformance.
"""

import yaml


def read_entry(path):
    """Project one fixture into the logical mapping used by the experiments.

    Report a malformed envelope as ValueError with the fixture path. Leave
    role-specific checks (including intentionally absent IDs) to the caller.
    Reading through the closing delimiter keeps body examples out of the data.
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
    if not isinstance(header, dict) or header.get("type") != "Catalog Entry":
        raise ValueError(f"{path}: expected an OKF Catalog Entry")
    entry = header.get("x-fak-catalog-entry")
    if not isinstance(entry, dict) or "x-fak-source-id" in header:
        raise ValueError(f"{path}: expected a catalog mapping without a source identity")

    # Never choose between competing discovery labels. A redirect can
    # legitimately omit both, so copy only fields present in the header.
    record = dict(entry)
    for key in ("title", "description"):
        if key in record:
            raise ValueError(f"{path}: {key} belongs in OKF frontmatter")
        if key in header:
            record[key] = header[key]
        elif record.get("type") in ("canonical", "reference"):
            raise ValueError(f"{path}: missing {key}")
    return record
