## ADDED Requirements

### Requirement: Reverse managed-source reconciliation

Each eligible owned managed source SHALL have at least one eligible canonical managed designation from its own catalog that matches its identity and actual destination. Assessment SHALL distinguish positive evidence, established absence and unverified absence. Independent findings SHALL remain reportable.

#### Scenario: Several units legitimately designate a source

- **WHEN** two canonical managed entries with distinct unit identities designate the same owned source and match its source identity
- **THEN** the reverse requirement is satisfied

#### Scenario: Owned orphan and ordinary Markdown

- **WHEN** complete relevant inspection finds an owned valid marked source without a qualifying designation and also an unmarked Markdown file
- **THEN** only the owned managed source fails reverse reconciliation

#### Scenario: Missing evidence could conceal a designation

- **WHEN** an unreadable eligible candidate could designate an unmatched owned source
- **THEN** absence remains unverified and established violations are retained
