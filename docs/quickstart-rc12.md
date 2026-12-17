**Want to use RC12 on a small Python project without installing Linux?** [Download GDN-RC12.html](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/rc12-workbench-1/GDN-RC12.html) · [Verify SHA-256](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/rc12-workbench-1/SHA256SUMS.txt) · [Open the browser guide](../workbench/README.md) · [Copy the guide for AI](workbench-help.md)

Open the saved file in desktop Chrome. Choose **Run example** or **Use my project**. The guide below covers the separate Linux source edition.

[![GDN RC12 · Copy the full demo for AI](../assets/guide-rc12.svg)](full-demo-rc12.md)

[**Full demo for AI**](full-demo-rc12.md) · [GDN home](../README.md) / [RC12 release](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc12) · [Switch to RC11](quickstart.md)

# Install GDN RC12

> **Check the file first.** This guide uses `GDN_0.4.5rc12_source.zip`. To try just the example without preparing Linux, [download the Virtual Preview and follow its guide](virtual-preview.md) and select **RC12** there. Linux is included in that file.

Run the release directly from its source ZIP. **Quickstart 1.1 only runs RC11**, including the copy in the RC12 tag. Skip that helper for this guide.

**`0.4.5rc12` · Linux VM · Python 3.11+ · Git**

Try a scripted repair offline without pip, a model or an API key. [Copy the entire RC12 guide for AI](full-demo-rc12.md) or expand **Ask AI** at any step. Paste the text into your chat and wait for one instruction at a time.

[Run the demo](#3-run-the-scripted-demo) · [Install the CLI](#install-the-python-command) · [Troubleshooting](#if-a-step-stops)

## 1. Get the files

[**Download the RC12 source ZIP**](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc12/GDN_0.4.5rc12_source.zip). Use an empty folder on a connected computer. Keep the original filenames and leave the ZIP packed. Skip GitHub’s **Code** menu and automatic archives.

Run this in that folder on Linux. Compare with the [release checksums](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc12/GDN_0.4.5rc12_SHA256SUMS.txt).

```sh
sha256sum -c <<'SUMS'
2900ac8b1ceea1030f7e70d649438ca377a609a196f63e008cdafa4fff6e2563  GDN_0.4.5rc12_source.zip
SUMS
```

Expect `OK` for each file. **Stop on any mismatch.** A matching hash confirms the file contents only.

<details>
<summary><strong>Ask AI · Check my download</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
I'm on OC Labs GDN RC12, step 1.
Ask what device I use, then help
me download and check the source
ZIP. Stop if a checksum differs.

Guide me one step at a time.
Tell me what to expect and wait
for my reply. Don't run commands
or skip any checks. Keep private
details out of chat.

Release 0.4.5rc12. Use the RC12
source directly. The RC11 helper
cannot run RC12.

Use a disposable Linux VM as a
non-root user with Python 3.11+,
Git, /usr/bin/unshare and
working user and PID namespaces.
Enforce external resource
limits. No credentials,
sensitive mounts or networking
beyond loopback. Read the
release SECURITY.md before
running code. Keep publication
under human control.

1. Get the files

Download the RC12 source ZIP (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc12/GDN_0.4.5rc12_source.zip). Use an empty folder on a connected computer. Keep the original filenames and leave the ZIP packed. Skip GitHub’s Code menu and automatic archives.

Run this in that folder on Linux. Compare with the release checksums (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc12/GDN_0.4.5rc12_SHA256SUMS.txt).

sha256sum -c <<'SUMS'
2900ac8b1ceea1030f7e70d649438ca377a609a196f63e008cdafa4fff6e2563  GDN_0.4.5rc12_source.zip
SUMS

Expect OK for each file. Stop on any mismatch. A matching hash confirms the file contents only.
```

</details>

## 2. Prepare the VM

> **Use a disposable Linux VM.** GDN executes code with your permissions. Read the [safety policy](../SECURITY.md) and the verified release’s `SECURITY.md` before execution. You are responsible for isolation even when the host check passes.

- Use a non-root account, Python 3.11+, Git and util-linux `/usr/bin/unshare` with working unprivileged user and PID namespaces.
- Prepare dependencies first. Remove credentials and sensitive mounts, restrict networking to loopback and enforce external CPU, memory, disk and process limits.
- Copy the ZIP to an empty writable folder in the VM. **Repeat the checksum block there** before continuing.

Extract into a new folder. Keep this terminal open for the rest of the demo.

```sh
work=$(mktemp -d "$PWD/gdn-rc12.XXXXXXXX") &&
python3 -m zipfile -e GDN_0.4.5rc12_source.zip "$work" &&
cd "$work/gdn-standalone-0.4.5rc12" &&
pwd
```

Review `README.md`, `SECURITY.md`, `review_demo/` and the code you plan to run. From the extracted folder, confirm the version and check the host.

```sh
python3 -E -s -B -m gdn_agent --version &&
python3 -E -s -B -m gdn_agent doctor
```

Look for **`0.4.5rc12`** and **`PARTIAL_PREFLIGHT_PASSED`**. Stop if either differs.

<details>
<summary><strong>Ask AI · Prepare my Linux VM</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
I'm on OC Labs GDN RC12, step 2.
Help me check my disposable
Linux virtual machine and verify
the files again before setup.
Ask what's ready and wait before
each step.

Guide me one step at a time.
Tell me what to expect and wait
for my reply. Don't run commands
or skip any checks. Keep private
details out of chat.

Release 0.4.5rc12. Use the RC12
source directly. The RC11 helper
cannot run RC12.

Use a disposable Linux VM as a
non-root user with Python 3.11+,
Git, /usr/bin/unshare and
working user and PID namespaces.
Enforce external resource
limits. No credentials,
sensitive mounts or networking
beyond loopback. Read the
release SECURITY.md before
running code. Keep publication
under human control.

Before extraction, repeat the following verification and require OK for every file.
sha256sum -c <<'SUMS'
2900ac8b1ceea1030f7e70d649438ca377a609a196f63e008cdafa4fff6e2563  GDN_0.4.5rc12_source.zip
SUMS

2. Prepare the VM

> Use a disposable Linux VM. GDN executes code with your permissions. Read the safety policy and the verified release’s SECURITY.md before execution. You are responsible for isolation even when the host check passes.

- Use a non-root account, Python 3.11+, Git and util-linux /usr/bin/unshare with working unprivileged user and PID namespaces.
- Prepare dependencies first. Remove credentials and sensitive mounts, restrict networking to loopback and enforce external CPU, memory, disk and process limits.
- Copy the ZIP to an empty writable folder in the VM. Repeat the checksum block there before continuing.

Extract into a new folder. Keep this terminal open for the rest of the demo.

work=$(mktemp -d "$PWD/gdn-rc12.XXXXXXXX") &&
python3 -m zipfile -e GDN_0.4.5rc12_source.zip "$work" &&
cd "$work/gdn-standalone-0.4.5rc12" &&
pwd

Review README.md, SECURITY.md, review_demo/ and the code you plan to run. From the extracted folder, confirm the version and check the host.

python3 -E -s -B -m gdn_agent --version &&
python3 -E -s -B -m gdn_agent doctor

Look for 0.4.5rc12 and PARTIAL_PREFLIGHT_PASSED. Stop if either differs.
```

</details>

## 3. Run the scripted demo

Review the example first. Use `--trust-job` only if you approve running the job and its candidate code in this VM. You keep the decision to publish.

```sh
python3 -E -s -B -m gdn_agent demo \
  --job "${work:?Repeat step 2}/example" --trust-job
```

### Read the result

Look for **`GDN 0.4.5rc12 | CHECKS_PASSED`**, `Attempt: 2` and `Publication authorized: NO`. Keep the candidate and evidence bundle, and save **`Evidence SHA-256`** separately from the VM. The nearby `Candidate SHA-256` identifies only the proposed code. Using it for the audit will block the check. To see both reviews, open `execution/manifest.json` inside the reported evidence folder.

| Fix | Checks | Scripted review |
| --- | --- | --- |
| 1 | 2 of 2 pass | **REJECT** · Allows `True` as a batch size. |
| 2 | 2 of 2 pass | **ACCEPT** · Rejects `True` and keeps the last partial batch. |

**The first rejection is expected.** Both fixes pass the tests. Only the second satisfies the reviewer. [See the example](../README.md#a-bug-both-tests-missed)

<details>
<summary><strong>Ask AI · Run and understand the demo</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
I'm on OC Labs GDN RC12, step 3.
Ask if I’ve checked the
disposable Linux VM and reviewed
the job. Explain the demo and
why the first rejection is
expected. Wait for my approval.

Guide me one step at a time.
Tell me what to expect and wait
for my reply. Don't run commands
or skip any checks. Keep private
details out of chat.

Release 0.4.5rc12. Use the RC12
source directly. The RC11 helper
cannot run RC12.

Use a disposable Linux VM as a
non-root user with Python 3.11+,
Git, /usr/bin/unshare and
working user and PID namespaces.
Enforce external resource
limits. No credentials,
sensitive mounts or networking
beyond loopback. Read the
release SECURITY.md before
running code. Keep publication
under human control.

Use the same terminal in the verified RC12 source root with the work variable from step 2. Require 0.4.5rc12 and PARTIAL_PREFLIGHT_PASSED before execution.
Never reuse an existing job path. If interrupted, preserve the journal and reconcile the process before continuing.

3. Run the scripted demo

Review the example first. Use --trust-job only if you approve running the job and its candidate code in this VM. You keep the decision to publish.

python3 -E -s -B -m gdn_agent demo \
  --job "${work:?Repeat step 2}/example" --trust-job

Read the result

Look for GDN 0.4.5rc12 | CHECKS_PASSED, Attempt: 2 and Publication authorized: NO. Keep the candidate and evidence bundle, and save Evidence SHA-256 separately from the VM. The nearby Candidate SHA-256 identifies only the proposed code. Using it for the audit will block the check. To see both reviews, open execution/manifest.json inside the reported evidence folder.

| Fix | Checks | Scripted review |
| --- | --- | --- |
| 1 | 2 of 2 pass | REJECT · Allows True as a batch size. |
| 2 | 2 of 2 pass | ACCEPT · Rejects True and keeps the last partial batch. |

The first rejection is expected. Both fixes pass the tests. Only the second satisfies the reviewer. See the example
```

</details>

## Audit the evidence

Use a separate clean environment that has never run the job or untrusted code. Verify its own RC12 source using steps 1 and 2. Copy the bundle there and retrieve the digest you saved separately. From the clean source root, replace both placeholders below.

```sh
python3 -E -s -B -m gdn_agent audit \
  --bundle /path/to/copied-bundle \
  --expected-digest YOUR_RETAINED_SHA256
```

`AUDIT_CONSISTENT` means the evidence passed consistency checks against that digest. Inspect the change and its tests yourself before deciding whether to use it.

<details>
<summary><strong>Ask AI · Check my evidence</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
I'm checking OC Labs GDN RC12
evidence. Explain how to audit
the bundle in a separate clean
environment with its saved
evidence hash. Ask what I see,
without asking me to upload the
bundle.

Guide me one step at a time.
Tell me what to expect and wait
for my reply. Don't run commands
or skip any checks. Keep private
details out of chat.

Release 0.4.5rc12. Use the RC12
source directly. The RC11 helper
cannot run RC12.

Use a disposable Linux VM as a
non-root user with Python 3.11+,
Git, /usr/bin/unshare and
working user and PID namespaces.
Enforce external resource
limits. No credentials,
sensitive mounts or networking
beyond loopback. Read the
release SECURITY.md before
running code. Keep publication
under human control.

Use Evidence SHA-256, not Candidate SHA-256.

Audit the evidence

Use a separate clean environment that has never run the job or untrusted code. Verify its own RC12 source using steps 1 and 2. Copy the bundle there and retrieve the digest you saved separately. From the clean source root, replace both placeholders below.

python3 -E -s -B -m gdn_agent audit \
  --bundle /path/to/copied-bundle \
  --expected-digest YOUR_RETAINED_SHA256

AUDIT_CONSISTENT means the evidence passed consistency checks against that digest. Inspect the change and its tests yourself before deciding whether to use it.
```

</details>

## Install the Python command

<details>
<summary><strong>Optional · Install the RC12 wheel in a virtual environment</strong></summary>

For a persistent `gdn` command, download the [RC12 wheel](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc12/gdn_standalone-0.4.5rc12-py3-none-any.whl) on the connected computer. Verify it there and again after transfer to the prepared VM from step 2.

```sh
sha256sum -c <<'SUMS'
70d51314493ccf2cc69d64c64e9dcb7072be2f57f983948bd888351f1edd3581  gdn_standalone-0.4.5rc12-py3-none-any.whl
SUMS
```

Continue only after `OK`. Review the package. Use a clean directory containing the wheel, with Python’s `venv` and pip available and no existing `gdn-venv` folder.

```sh
python3 -m venv gdn-venv &&
. gdn-venv/bin/activate &&
python -m pip install --no-index --no-deps \
  ./gdn_standalone-0.4.5rc12-py3-none-any.whl &&
gdn --version &&
gdn doctor
```

Expect `0.4.5rc12` and `PARTIAL_PREFLIGHT_PASSED`. The command is available while the environment is active. For real jobs, read `docs/operator-guide.md` in the verified source and review your profiles and workers. External providers may charge for inference.

</details>

<details>
<summary><strong>Ask AI · Do I need the wheel?</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
I'm trying the optional OC Labs
GDN RC12 wheel. Ask whether I
need it. If so, walk me through
verification and offline
installation in a disposable
Linux VM, one step at a time.

Guide me one step at a time.
Tell me what to expect and wait
for my reply. Don't run commands
or skip any checks. Keep private
details out of chat.

Release 0.4.5rc12. Use the RC12
source directly. The RC11 helper
cannot run RC12.

Use a disposable Linux VM as a
non-root user with Python 3.11+,
Git, /usr/bin/unshare and
working user and PID namespaces.
Enforce external resource
limits. No credentials,
sensitive mounts or networking
beyond loopback. Read the
release SECURITY.md before
running code. Keep publication
under human control.

Install the Python command

Optional · Install the RC12 wheel in a virtual environment

For a persistent gdn command, download the RC12 wheel (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc12/gdn_standalone-0.4.5rc12-py3-none-any.whl) on the connected computer. Verify it there and again after transfer to the prepared VM from step 2.

sha256sum -c <<'SUMS'
70d51314493ccf2cc69d64c64e9dcb7072be2f57f983948bd888351f1edd3581  gdn_standalone-0.4.5rc12-py3-none-any.whl
SUMS

Continue only after OK. Review the package. Use a clean directory containing the wheel, with Python’s venv and pip available and no existing gdn-venv folder.

python3 -m venv gdn-venv &&
. gdn-venv/bin/activate &&
python -m pip install --no-index --no-deps \
  ./gdn_standalone-0.4.5rc12-py3-none-any.whl &&
gdn --version &&
gdn doctor

Expect 0.4.5rc12 and PARTIAL_PREFLIGHT_PASSED. The command is available while the environment is active. For real jobs, read docs/operator-guide.md in the verified source and review your profiles and workers. External providers may charge for inference.
```

</details>

## If a step stops

| Symptom | Next step |
| --- | --- |
| Wrong version or hash | Stop and get the named RC12 files again. Keep RC11 and RC12 in separate folders. |
| Host check blocked | Check Python, Git and namespace support. Keep the VM restrictions in place and stay non-root. |
| Interrupted job | Preserve the journal and reconcile the original process. Never retry automatically or reuse a job path. |
| Different verdict | Retain the original evidence. [Report a sanitised result](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1). Keep security concerns and private data out of public issues. |

<details>
<summary><strong>Ask AI · Help me with this error</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
I'm stuck installing OC Labs GDN
RC12. Ask which step failed and
for a redacted message. Explain
one safe next step. Do not retry
an interrupted job or bypass
checks.

Guide me one step at a time.
Tell me what to expect and wait
for my reply. Don't run commands
or skip any checks. Keep private
details out of chat.

Release 0.4.5rc12. Use the RC12
source directly. The RC11 helper
cannot run RC12.

Use a disposable Linux VM as a
non-root user with Python 3.11+,
Git, /usr/bin/unshare and
working user and PID namespaces.
Enforce external resource
limits. No credentials,
sensitive mounts or networking
beyond loopback. Read the
release SECURITY.md before
running code. Keep publication
under human control.

Ask for the exact public step text if needed. Do not guess commands.

If a step stops

| Symptom | Next step |
| --- | --- |
| Wrong version or hash | Stop and get the named RC12 files again. Keep RC11 and RC12 in separate folders. |
| Host check blocked | Check Python, Git and namespace support. Keep the VM restrictions in place and stay non-root. |
| Interrupted job | Preserve the journal and reconcile the original process. Never retry automatically or reuse a job path. |
| Different verdict | Retain the original evidence. Report a sanitised result (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1). Keep security concerns and private data out of public issues. |
```

</details>

[GDN home](../README.md) · [RC12 release notes](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc12) · [Install RC11](quickstart.md)
