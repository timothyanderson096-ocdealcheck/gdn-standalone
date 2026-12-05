# GDN | Your tools. Your choice.

**A free, open-source engineering verification option for AI-assisted software development.**

**Phase One developer preview, v0.4.5rc11. Not for production use.**

You don't need to replace your existing development tools to improve how you verify software.

GDN is a Python tool that coordinates scoped engineering changes, configured checks, separate review, bounded repair and an evidence trail. Human approval remains mandatory before upstream publication; GDN does not publish upstream changes automatically.

## Why consider GDN?

- Free and open source under Apache-2.0.
- No GDN subscription, mandatory registration or activation.
- An additional option for existing engineering workflows.
- Separate verification and evidence-based acceptance.
- Bounded repair and transparent engineering records.
- Human authority over engineering decisions and publication.

## Engineering evidence

In seven published controlled engineering cases, the GDN method produced six verified repairs, compared with three using a matched single-agent baseline.

Explore the [published engineering evidence](https://github.com/timothyanderson096-ocdealcheck/gdn-engineering-benchmarks). These historical method experiments are limited to the documented conditions and do not establish universal performance or independently validate the standalone release.

## Our development objectives

OC Labs aims to reduce unnecessary computational work while maintaining verification quality and human authority. Improvements are measured against defined internal baselines. Comparative efficiency figures will be published with their methodology, workload, version and limitations when supported by reproducible evidence. We do not claim superiority over competing products without supporting comparative evidence.

**Keep your tools. Explore your options. Verify the outcome.**

External AI provider charges may apply.

## Hybrid V1 research update — 5 December 2026

Our offline folder-guided hybrid prototype reduced serialized request data by **59.35% across 15 synthetic workloads**, reaching **59.44%** on the hard workload group. Local prototype CPU time fell **44.49%** overall; all 93 fixed-candidate fixture checks passed. The prototype retains separate creator/verifier routing and a human publication gate in its design.

These results compare against a simplified mock controller, not the released GDN engine or live AI inference. They do not establish total AI computational, financial, or end-to-end time savings. The 50% validated computational savings target remains open.

### Illustrative future cost savings

GDN Phase One remains free and open source. If future real-model testing establishes equivalent reductions in **billable computational cost**, at the observed hard-workload payload reduction of 59.44%, a comparable $1,000 computational workload would cost $405.60, representing $594.40 in potential savings. At the combined payload reduction of 59.35%, the analogous illustrative saving would be $593.50 per $1,000. These are conditional scenarios at unchanged workload and pricing, not measured savings, forecasts or guarantees. Request bytes do not directly determine inference costs; provider usage, output tokens, caching, verification and retries must also be measured. External provider charges may apply even though GDN is free.

[Read the benchmark results, methodology and limitations](https://github.com/timothyanderson096-ocdealcheck/gdn-engineering-benchmarks/blob/main/evidence/2026-12-05-hybrid-v1-prototype.md).

## Distribution

Download the verified assets from [GDN Phase One v0.4.5rc11](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc11):

- [`GDN_0.4.5rc11_source.zip`](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_source.zip) — complete released source.
- [`gdn_standalone-0.4.5rc11-py3-none-any.whl`](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/gdn_standalone-0.4.5rc11-py3-none-any.whl) — Python installation wheel.
- [`GDN_0.4.5rc11_SHA256SUMS.txt`](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_SHA256SUMS.txt) — verification checksums (also covers the separately available [release notes](GDN_0.4.5rc11_RELEASE_NOTES.md)).

The automatically generated GitHub source archives contain the repository landing-page snapshot, not the complete GDN product. Use the explicitly named source ZIP above.

 Read the source README and SECURITY.md before running GDN. The frozen RC11 passed 276 internal regression tests. The licensed repackaging retains the tested runtime. Intended-host containment, independent-model inference and comparative superiority remain unverified.

**GDN is not a security sandbox.** Real jobs require a reviewed disposable non-root Linux VM with no credentials or sensitive mounts, externally enforced resource limits and loopback-only networking. Audit evidence on a separate, clean installation. See [SECURITY.md](SECURITY.md).

## Independent evaluation

Independent technical feedback is welcome, including failed runs, reproducible defects and design critiques. Start with the documentation and safety requirements above. Share non-sensitive findings through [the public evaluation thread](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1). There is no requirement to register, endorse or star the project.

### Reproduce the verification workflow

Try the [independent verification challenge](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1): reproduce the bundled scripted demonstration, run the isolated synthetic regression suite and audit evidence on a separate clean installation. Failed reproductions are welcome. Follow the security requirements above; these exercises do not qualify real-model independence or production security.

Copyright 2026 Timothy Anderson. [Apache License 2.0](LICENSE). Free distribution, optional usage registration, no activation or telemetry. External model providers may charge separately.
