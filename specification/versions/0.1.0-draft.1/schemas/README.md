# FAK structural schemas

These JSON Schema Draft 2020-12 documents are normative companions to the [FAK Specification](../SPEC.md) for `0.1.0-draft.1`. They validate projected logical records after safe YAML parsing. They can be loaded and evaluated offline by registering the bundled schemas by their `$id` values. The IDs are reference identifiers. No network fetch is required. Assess the actual file-backed manifest and registry names and placement under [FAK §§3.3–3.4 and 6](../SPEC.md#33-base-manifest). The projected inputs below carry no filename or directory evidence.

| Schema | Input |
|---|---|
| [manifest](manifest.schema.json) | Extracted `x-fak-knowledge-base` mapping plus the outer OKF `title` and `description`. |
| [registry](registry.schema.json) | Extracted `x-fak-registry` mapping plus the outer OKF `title` and `description` when present. |
| [catalog entry](catalog-entry.schema.json) | Extracted `x-fak-catalog-entry` mapping plus the outer OKF `title` and `description` when present. `oneOf` selects a role by its explicit `type`. |
| [managed source](managed-source.schema.json) | Object containing only the source's top-level `x-fak-source-id`. |
| [common](common.schema.json) | Shared lexical definitions. This is referenced by the four entry schemas. |

Use the version of the declaring artifact to select the schema. Its descendant entries and descriptors inherit the version. See [SPEC 3.2](../SPEC.md#32-project-the-logical-record) for projection, including how to handle a duplicate discovery field across the envelope and FAK mapping before flattening.

Closed mappings prevent core field typos. An `attributes` mapping may contain any properties whose values already satisfy the logical data model. The schema does not infer policy from metadata.

The identity pattern splits the first period by using a descriptor pattern that cannot contain periods. The address pattern accepts only the typed structure and encoded lexical form. Its end assertion checks that no character remains, including a terminal newline. Neither pattern performs decoding or equality. Valid Unicode scalars are a logical data requirement. Address UTF-8 and comparison, YAML duplicate keys and aliases, collision assessment, and authorization and retrieval must be assessed separately.

See the [verification instructions](../VERIFICATION.md) for an offline way to load all references and exercise positive and negative records. When updating a shared constraint, reconcile its prose, dependent schemas and representative positive and negative cases together, and record any changes to the versioned contract.
