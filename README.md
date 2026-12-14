![OC Labs · GDN Phase One — Your tools. Your choice.](assets/gdn.svg)

**GDN checks AI-assisted code changes.** It runs your tests, gets a separate review and saves the evidence. You decide what to ship.

[![Download GDN free](assets/download.svg)](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_source.zip)

[Quick start](docs/quickstart.md) · [Wheel](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/gdn_standalone-0.4.5rc11-py3-none-any.whl) · [Checksums](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_SHA256SUMS.txt) · [Release notes](GDN_0.4.5rc11_RELEASE_NOTES.md)

**Free and open source** under Apache 2.0. No sign-up, activation or telemetry. The button downloads the [RC11 developer preview](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc11) source ZIP. GitHub’s **Code** menu downloads the project page and Quickstart helper.

## A bug both tests missed

Ask for five items in batches of two. The original function drops item five. Both fixes keep it and pass both tests. A scripted reviewer spots a difference when someone gives `True` as the batch size.

![The scripted reviewer rejects fix one because it accepts True as a batch size. Fix two passes both checks and rejects True.](assets/repair.svg)

<details>
<summary><strong>Why did the reviewer reject the first fix?</strong></summary>

In Python, `isinstance(True, int)` returns `True`. The first fix accidentally allowed a boolean where the task required a positive integer. Neither configured check covered this input. The scripted reviewer caught the regression and gave the builder a reason to try again. The second fix preserved strict validation and kept the final batch.

The demo uses scripted workers and needs no AI model or API key. GDN records the decisions and leaves publication to a human. [Inspect the sample result](docs/demo-result.json).

</details>

## Try it locally

**New: [RC12 developer preview downloads](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc12).** The existing Quickstart helper below remains pinned to RC11; follow the RC12 source README for RC12.

**Quickstart 1.1** · Phase One developer preview v0.4.5rc11

The [Quickstart guide](docs/quickstart.md) covers the verified source download, offline setup and demo. The optional [Python helper](quickstart.py) checks the release archive, creates a fresh workspace and shows both verdicts from your run. The demo requires Python 3.11+, Git and Linux with working user and PID namespaces.

**Read [SECURITY.md](SECURITY.md) before running code.** GDN executes candidate code with the job account’s permissions. Use a disposable, non-root Linux VM with external resource limits, no credentials or sensitive mounts, and networking restricted to loopback. GDN relies on the host for isolation. This preview is for evaluation only. External model providers may charge for real jobs.

## RC12 released — 14 December 2026

**Same verification, less hashing work.** Our public-source refinement measured 33.79% less CPU for a 32-small-file fingerprinting workload, and passed 286 internal tests. The complete scripted repair did not show a speedup. [Read the candidate results and inspect the engine patch](docs/rc12/README.md). **[Download RC12 source ZIP or Python wheel](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc12)** — both release asset SHA-256 digests match the tested packages. RC11 remains available, including its original Quickstart 1.1.

## Check the evidence

| Scope | Result |
|---|---|
| [Free RC11 release](GDN_0.4.5rc11_RELEASE_NOTES.md) | 276 internal regression tests passed on the frozen developer preview. |
| [Seven historical engineering cases](https://github.com/timothyanderson096-ocdealcheck/gdn-engineering-benchmarks) | The GDN method verified 6 of 7 repairs. The matched single-agent baseline verified 3 of 7. |
| [12 December 2026 research](https://github.com/timothyanderson096-ocdealcheck/gdn-engineering-benchmarks/tree/main/evidence/2026-12-12-gdn-astra) | Compare CPU time for this same scripted repair across three builds, inspect raw timings and try a separate Python repair. |

The [earlier Hybrid V1 study](https://github.com/timothyanderson096-ocdealcheck/gdn-engineering-benchmarks/blob/main/evidence/2026-12-05-hybrid-v1-prototype.md) measured offline request size and local CPU time. The research results apply only to the experiments described. Independent validation of the standalone preview remains open.

## Help test GDN

[Share a result or report a failed run](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1). Include your operating system, Python version, command and observed result. Remove private data first. For security concerns, follow the [private reporting guidance](SECURITY.md).

Copyright 2026 Timothy Anderson · OC Labs · [Apache 2.0](LICENSE) · [Notice](NOTICE)
