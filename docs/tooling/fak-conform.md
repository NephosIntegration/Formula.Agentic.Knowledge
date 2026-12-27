---
type: Reference
title: fak-conform tooling and specification compatibility
description: Find the independent conformance CLI, its development status and how it coordinates with the FAK specification.
x-fak-source-id: fak-conform-tooling-source.46c953c0-ad01-4a3b-a538-cda511663fa0
tags:
  - tooling
  - conformance
---

# fak-conform tooling and specification compatibility

`fak-conform` is an optional standalone CLI planned for read-only local FAK conformance assessment and optional quality lint. Its [independent repository](https://github.com/NephosIntegration/Formula.Agentic.Knowledge.CLI.Conformance) owns the implementation, tooling architecture, diagnostic and report contracts, research and distribution. It is in development and incubation. The Linux and Windows POC-01 research is available in its project knowledge. The project has no formal CLI release or production implementation approval.

The [FAK release index](../../specification/README.md) designates the upstream contract. Tooling compatibility is a claim about an identified version and immutable source revision, the associated schemas and pinned OKF rules, and declared assessment limits. The CLI project reviews updates explicitly and coordinates formal release with FAK. See [D029](../decisions/d029-reference-tooling-and-repository-boundaries.md).

The [existing project registry](../../registry.md) advertises the tool's own FAK base. The descriptor identity was checked against its [manifest at the merged baseline](https://github.com/NephosIntegration/Formula.Agentic.Knowledge.CLI.Conformance/blob/4836893953efb6b9fdfd6db5ffeefa1b4a2c7321/knowledge.md). Discovery through the registry is subject to independent authorization.
