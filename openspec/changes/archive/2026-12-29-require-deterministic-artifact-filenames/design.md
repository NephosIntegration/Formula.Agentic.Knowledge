# Design

## Entry names and retrieval

Check the recorded directory entry separately from content. A case-insensitive lookup can succeed with the wrong spelling. An authorized same-directory link preserves the entry name even when its destination has a different basename. Validate the opened content as the expected role and keep relative locators anchored at the base root or declared registry directory. Checking only the final target name would reject valid aliases.

## Catalog membership

Use established manifest and registry roles within authorized catalog scope. Apply the exclusion whether or not registry validation is requested. A blanket basename exclusion would remove legitimate catalog entries, and requiring registry discovery would expand scope for standalone assessments.

## Boundary evidence

A missing entry at a selected base root differs from a missing entry at an ordinary subdirectory. A known entry with an unresolved link establishes its name, while any conclusion that requires opening it remains unverified. Independent membership and reverse reconciliation still require sufficient evidence.
