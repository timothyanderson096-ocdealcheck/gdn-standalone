## [Download GDN RC12 for desktop](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/rc12-workbench-1/GDN-RC12.html)

**One HTML file · Linux and Python included · No API key required**

[Download as ZIP](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/rc12-workbench-1/GDN-RC12.zip) · [Verify SHA-256](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/rc12-workbench-1/SHA256SUMS.txt) · [Step-by-step help](workbench/README.md) · [Copy the whole guide for AI](docs/workbench-help.md)

1. Save **GDN-RC12.html** and match its SHA-256 to the checksum file. If you chose the ZIP, extract it first.
2. Open the saved HTML in desktop Chrome. Choose **Run example** or **Use my project**.
3. Leave the tab open for a few minutes. Save your evidence ZIP before closing.

**Bring your own Python project.** Test a change to one trusted module with up to seven supporting files. You choose the examples, review the change and decide what to keep. Use ChatGPT, Claude, Gemini, another text chat or your own code. ChatGPT is the first option. Copy and paste only what you can share. The app makes no automatic AI calls.

**Browser preview** · [Desktop Chromium tested on Windows, macOS and Linux](workbench/README.md#desktop-test-record). Use the source edition for custom dependencies, larger jobs or automated workers. [See what the checks cover](workbench/README.md#limits-and-recovery).

**On a phone?** [See the five-item example](#a-bug-both-tests-missed) without installing anything.

## Choose your installation

**Prefer the RC11 and RC12 VirtualBox demo?** [**Download the OVA**](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/linux-preview-1/GDN-Virtual-Preview.ova) · [Start here](docs/virtual-preview.md) · [SHA-256](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/linux-preview-1/SHA256SUMS.txt)

The preview includes RC12 and RC11 on one virtual disk. You’ll need a 64-bit Intel or AMD PC and Oracle VirtualBox. The demo has been tested in QEMU. Full VirtualBox desktop testing is still pending.

| What you want | Steps | AI help |
| --- | --- | --- |
| Small Python repairs | [Workbench](workbench/README.md) | [Copy guide](docs/workbench-help.md) |
| VirtualBox demo | [Start](docs/virtual-preview.md) | [Copy demo guide](docs/full-demo-virtual.md) |
| From source | [RC12](docs/quickstart-rc12.md) | [Copy RC12 guide](docs/full-demo-rc12.md) |
| Original | [RC11](docs/quickstart.md) | [Copy RC11 guide](docs/full-demo-rc11.md) |

**Want a hand?** Choose a link under **AI help**. Copy the whole text block and paste it into your chat for one step at a time. [Unsure where to start?](#get-help-from-an-ai-assistant)

## Try it locally

[![OC Labs GDN · Copy the full RC12 demo for AI](assets/gdn-full-demo.svg)](docs/full-demo-rc12.md)

[![Install RC12 · New installs](assets/start-rc12.svg)](docs/quickstart-rc12.md) [![Install RC11 · Original release](assets/start-rc11.svg)](docs/quickstart.md)

For the full command-line workflow, start with the **RC12 source ZIP**. Choose **RC11** to repeat the original process. The virtual preview above runs only the bundled example.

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

In Workbench, select **Copy help for this step**. For other ways to install, open [RC12](docs/quickstart-rc12.md), [RC11](docs/quickstart.md) or [Virtual Preview](docs/virtual-preview.md). Expand **Ask AI** beside that step. Use the copy icon or select the text in the box. Paste it into your chat outside the demo.

**If you’re unsure which guide to use**, copy this message.

```text
Help me choose how to try OC Labs GDN.
Ask what device I use and which file I have.
Wait for my answer before giving instructions.

If I only have a phone or no suitable PC,
explain this example without installing anything.
Five items should form two pairs and a single item.
The original code loses item five. Both proposed
fixes pass the tests. A scripted reviewer rejects
the first because it also allows True as a batch
size. The second keeps the positive-integer rule.

For a small Python change, offer RC12 Workbench
in desktop Chrome. Help me verify the named HTML
release asset and run the example. Linux is built in.
I can use manual chat prompts or my own code.

For source ZIPs, RC12 is the suggested starting
point. RC11 is the original release. Both need a
disposable Linux VM with a non-root account.
For a guided demo on a 64-bit Intel or AMD PC,
use the Virtual Preview guide with Oracle VirtualBox.
Linux and both releases are included in the OVA.
For a source installation, use the matching ZIP guide.

Give one step at a time and say what to expect.
Wait for me. Keep all checks in place. Do not run
commands, request uploads or ask for secrets.
```

**Already started?** Jump to [RC12 troubleshooting](docs/quickstart-rc12.md#if-a-step-stops), [RC11 troubleshooting](docs/quickstart.md#if-a-step-stops) or [Virtual Preview troubleshooting](docs/virtual-preview.md#stuck).

## Help test GDN

[Share a result or report a failed run](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1). For Workbench, include your operating system, browser version and result. Keep code and evidence ZIPs private. For the command line, include your Python version, command and observed result. Remove private data first. For security concerns, follow the [private reporting guidance](SECURITY.md).

Copyright 2026 Timothy Anderson · OC Labs · [Apache 2.0](LICENSE) · [Notice](NOTICE)
