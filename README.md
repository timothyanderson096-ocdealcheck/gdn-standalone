[![OC Labs GDN · Copy the full RC12 demo for AI](assets/gdn-full-demo.svg)](docs/full-demo-rc12.md)

**One paste into your AI assistant.** Open [**RC12**](docs/full-demo-rc12.md) or [**RC11**](docs/full-demo-rc11.md), copy the whole block and paste it into chat. Your assistant can guide you one step at a time.

## Try it locally

[![Install RC12 · New installs](assets/start-rc12.svg)](docs/quickstart-rc12.md) [![Install RC11 · Original release](assets/start-rc11.svg)](docs/quickstart.md)

> **New to GDN?** It checks AI-assisted code changes and saves the evidence. You decide what to ship. [See the example](#a-bug-both-tests-missed) without installing anything, or [ask your AI assistant](#get-help-from-an-ai-assistant) for help with a single step.

<details>
<summary><strong>Ask AI · Which version should I try?</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
I'm new to OC Labs GDN. Ask what
device I use. Can I try RC12 in
a disposable Linux virtual
machine, or should we start with
the example? Explain one step at
a time and wait for me.

RC12 is recommended for new
users. RC11 reproduces the
original demo. Both need a
disposable non-root Linux VM
with Python 3.11+, Git and
working user and PID namespaces.
If my device isn't suitable,
explain the five-item batching
example without installing
anything.
```

</details>

Start with **[RC12](docs/quickstart-rc12.md)** unless you want to repeat the original **[RC11](docs/quickstart.md)** demo.

**Linux VM · Python 3.11+ · Git**

The scripted demo runs offline without pip, an account or an API key. Both developer previews are free under [Apache 2.0](LICENSE), with no activation or telemetry.

> **Before running code** — Read the [safety requirements](SECURITY.md) and the release’s `SECURITY.md`. GDN runs code with your permissions. Use a disposable non-root VM with external resource limits, no credentials or sensitive mounts and only loopback networking. The host provides isolation.

<details>
<summary><strong>Direct downloads · Source ZIP, wheel and checksums</strong></summary>

Use the named assets below. GitHub’s **Code** menu and automatic source archives contain a snapshot of this repository. The engine is in the release packages.

| Release | Source | Install | Verify |
| --- | --- | --- | --- |
| [RC12](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc12) | [ZIP](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc12/GDN_0.4.5rc12_source.zip) | [Wheel](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc12/gdn_standalone-0.4.5rc12-py3-none-any.whl) | [SHA-256](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc12/GDN_0.4.5rc12_SHA256SUMS.txt) |
| [RC11](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc11) | [ZIP](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_source.zip) | [Wheel](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/gdn_standalone-0.4.5rc11-py3-none-any.whl) | [SHA-256](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_SHA256SUMS.txt) |

</details>

## A bug both tests missed

Ask for five items in batches of two. The original function drops item five. Both fixes keep it and pass both tests. A scripted reviewer spots a difference when someone gives `True` as the batch size.

![The scripted reviewer rejects fix one because it accepts True as a batch size. Fix two passes both checks and rejects True.](assets/repair.svg)

<details>
<summary><strong>Why did the reviewer reject the first fix?</strong></summary>

In Python, `isinstance(True, int)` returns `True`. The first fix accidentally allowed a boolean where the task required a positive integer. Neither configured check covered this input. The scripted reviewer caught the regression and gave the builder a reason to try again. The second fix preserved strict validation and kept the final batch.

The demo uses scripted workers and needs no AI model or API key. GDN records the decisions and leaves publication to a human. [Inspect the RC11 sample result](docs/demo-result.json).

</details>

<details>
<summary><strong>Ask AI · Explain this example</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
In the OC Labs GDN demo, both
fixes pass two tests. Why does
the reviewer reject the fix that
accepts True as a batch size?
Explain it with five items in
pairs, without running any code.

The original drops the last
item. The first fix keeps it but
allows True as a batch size
because Python treats bool as a
subclass of int. The second
keeps the item and rejects True.
Both fixes pass the configured
checks.
```

</details>

## RC12 released — 14 December 2026

**Same verification, less hashing work.** Our public-source refinement measured 33.79% less CPU for a 32-small-file fingerprinting workload, and passed 286 internal tests. The complete scripted repair did not show a speedup. [Read the candidate results and inspect the engine patch](docs/rc12/README.md). **[Download RC12 source ZIP or Python wheel](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc12)** — both release asset SHA-256 digests match the tested packages. RC11 remains available, including its original Quickstart 1.1.

## Check the evidence

| Scope | Result |
|---|---|
| [Free RC11 release](GDN_0.4.5rc11_RELEASE_NOTES.md) | 276 internal regression tests passed on the frozen developer preview. |
| [Seven historical engineering cases](https://github.com/timothyanderson096-ocdealcheck/gdn-engineering-benchmarks) | The GDN method verified 6 of 7 repairs. The matched single-agent baseline verified 3 of 7. |
| [12 December 2026 research](https://github.com/timothyanderson096-ocdealcheck/gdn-engineering-benchmarks/tree/main/evidence/2026-12-12-gdn-astra) | Compare CPU time for this same scripted repair across three builds, inspect raw timings and try a separate Python repair. |

The [earlier Hybrid V1 study](https://github.com/timothyanderson096-ocdealcheck/gdn-engineering-benchmarks/blob/main/evidence/2026-12-05-hybrid-v1-prototype.md) measured offline request size and local CPU time. The research results apply only to the experiments described. Independent validation of the standalone preview remains open.

## Get help from an AI assistant

Open the [RC12 guide](docs/quickstart-rc12.md) or [RC11 guide](docs/quickstart.md). At each step, expand **Ask AI**, copy the message and paste it into your assistant. It includes your version and the instructions for that step. If you’re unsure where to start, copy this message.

```text
I'm new to OC Labs GDN. Ask
which version and step I'm on
and what I see. Explain one
thing at a time, keep all checks
in place and wait for my reply.
Don't run anything.

Both versions require a
disposable non-root Linux VM. If
that is unavailable, show me how
a reviewer catches an invalid
batch size even when both tests
pass. Do not ask for passwords
or private code.
```

**On a phone?** [Follow the example](#a-bug-both-tests-missed) right here. Running the demo requires a disposable Linux virtual machine, a separate computer environment you can discard afterwards.

You only need the public instructions for this conversation. Keep passwords, API keys and private files out of the chat. The scripted demo itself works without AI.

## Help test GDN

[Share a result or report a failed run](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1). Include your operating system, Python version, command and observed result. Remove private data first. For security concerns, follow the [private reporting guidance](SECURITY.md).

Copyright 2026 Timothy Anderson · OC Labs · [Apache 2.0](LICENSE) · [Notice](NOTICE)
