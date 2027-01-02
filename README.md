# BeaverFever

BeaverFever is a planned, self-hosted companion for comparing Timberborn saves and testing ideas before you build.

[![Stage: planning](https://img.shields.io/badge/stage-planning-26352E)](https://github.com/lusoris/BeaverFever/milestones)
[![License: EUPL 1.2](https://img.shields.io/badge/license-EUPL_1.2-527D70)](LICENSE)
[![Work packages: 29](https://img.shields.io/badge/work_packages-29-C49A61)](docs/plan.json)

<img src="docs/art/lockup-dark.svg" width="100%" alt="BeaverFever • Your wood. Your beaver. Your business.">

**[Try the stock transfer example](https://lusoris.github.io/BeaverFever/#example)** · [Follow the roadmap](https://lusoris.github.io/BeaverFever/#roadmap) · [Read the design](DESIGN.md)

## Did we use 30 logs, or did somebody move them?

One district lost 30 logs. The next gained 30. A district report can make that look like a shortage. Counting both stores shows the settlement still has 100 logs.

The first version aims to answer three questions.

- **What changed?** Compare snapshots and show where the evidence runs out.
- **What limits production?** Follow materials, routes and shared capacity back to their sources.
- **What would help?** Compare an intervention with doing nothing, including assumptions and uncertainty.

The example uses invented numbers. There is no save importer or installable release yet. Please keep personal saves and game files out of public issues.

## Get involved

[Share a planning problem](https://github.com/lusoris/BeaverFever/issues/new) with a small made-up example. Include the two choices you would compare and what would make you choose one over the other.

The name pairs *beaver* with the fever to build one more dam. Say it **BEE-ver FEE-ver**. [Watch the short motto reel](docs/art/BeaverFever_Motto_Reel_Compact.gif).

Unofficial fan project, independent of Mechanistry. Original code and documentation use [EUPL-1.2](LICENSE). The [brand assets](docs/art/NOTICE.txt) are reserved.

<!-- praetor:readme-governance:start -->
[![HISS Adopted][praetor-hiss-badge]][praetor-hiss-agents]

Praetor manages this repository's declared governance policy. This managed
block records adoption state; it is not a verification certificate.

**Verification**: `make verify-all` runs the repository's configured
verification cascade.

**HISS Audit**: `praetorctl audit` enforces policy, generated-surface
integrity, and the debt ratchet.

**Context Sync**: `praetorctl compile-context --verify` verifies every
generated agent context against `AGENTS.md`.

**Debt Baseline**: `.standards-baseline.json` anchors the debt ratchet at
0 recorded infractions; audit forbids growth.

[praetor-hiss-badge]: https://img.shields.io/badge/Standards-HISS%20Adopted-blue
[praetor-hiss-agents]: https://github.com/lusoris/BeaverFever/blob/HEAD/AGENTS.md
<!-- praetor:readme-governance:end -->
