[![GDN RC11 · Copy the full demo for AI](../assets/guide-rc11.svg)](full-demo-rc11.md)

[**Full demo for AI**](full-demo-rc11.md) · [GDN home](../README.md) / [RC11 release](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc11) · [Switch to RC12](quickstart-rc12.md)

# Install GDN RC11

> **Check the file first.** This guide uses `GDN_0.4.5rc11_source.zip`. To try just the example without preparing Linux, [download the Virtual Preview and follow its guide](virtual-preview.md) and select **RC11** there. Linux is included in that file.

Use the original **Quickstart 1.1** helper. It verifies the RC11 ZIP, prepares a fresh workspace and prints both review decisions.

**`0.4.5rc11` · Linux VM · Python 3.11+ · Git**

Try a scripted repair offline without pip, a model or an API key. [Copy the entire RC11 guide for AI](full-demo-rc11.md) or expand **Ask AI** at any step. Paste the text into your chat and wait for one instruction at a time.

[Run the demo](#3-run-the-scripted-demo) · [Install the CLI](#install-the-python-command) · [Troubleshooting](#if-a-step-stops)

## 1. Get two files

[**Download the RC11 source ZIP**](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_source.zip) and [**quickstart.py**](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/blob/08a55f62cdca96d5ad48353fb520bbdd6bc2017a/quickstart.py) (choose **Download raw file**). Use an empty folder on a connected computer. Keep the original filenames and leave the ZIP packed. Skip GitHub’s **Code** menu and automatic archives.

Run this in that folder on Linux. Compare with the [release checksums](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_SHA256SUMS.txt) for the ZIP. The second line checks the pinned helper.

```sh
sha256sum -c <<'SUMS'
0bf43880fdc62d2ea717b7ce612305e6f136cee92bc9590ff998640d1566a8e5  GDN_0.4.5rc11_source.zip
569128e534bb522fe0e7437571e5e131f3282efc761f73c99f35d58abf7f1769  quickstart.py
SUMS
```

Expect `OK` for each file. **Stop on any mismatch.** A matching hash confirms the file contents only.

<details>
<summary><strong>Ask AI · Check my download</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
I'm on OC Labs GDN RC11, step 1.
Ask what device I use, then help
me download and check the source
ZIP and Quickstart 1.1 helper.
Stop if a checksum differs.

Guide me one step at a time.
Tell me what to expect and wait
for my reply. Don't run commands
or skip any checks. Keep private
details out of chat.

Release 0.4.5rc11. Quickstart
1.1 uses RC11 only.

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

1. Get two files

Download the RC11 source ZIP (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_source.zip) and quickstart.py (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/blob/08a55f62cdca96d5ad48353fb520bbdd6bc2017a/quickstart.py) (choose Download raw file). Use an empty folder on a connected computer. Keep the original filenames and leave the ZIP packed. Skip GitHub’s Code menu and automatic archives.

Run this in that folder on Linux. Compare with the release checksums (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_SHA256SUMS.txt) for the ZIP. The second line checks the pinned helper.

sha256sum -c <<'SUMS'
0bf43880fdc62d2ea717b7ce612305e6f136cee92bc9590ff998640d1566a8e5  GDN_0.4.5rc11_source.zip
569128e534bb522fe0e7437571e5e131f3282efc761f73c99f35d58abf7f1769  quickstart.py
SUMS

Expect OK for each file. Stop on any mismatch. A matching hash confirms the file contents only.
```

</details>

## 2. Prepare the demo environment

> **Use a disposable Linux VM.** GDN executes code with your permissions. Read the [safety policy](../SECURITY.md) and the verified release’s `SECURITY.md` before execution. You are responsible for isolation even when the host check passes.

- Use a non-root account, Python 3.11+, Git and util-linux `/usr/bin/unshare` with working unprivileged user and PID namespaces.
- Prepare dependencies first. Remove credentials and sensitive mounts, restrict networking to loopback and enforce external CPU, memory, disk and process limits.
- Copy both files to an empty writable folder in the VM. **Repeat the checksum block there** before continuing.

Review `quickstart.py`, then run these commands in the folder containing both files.

```sh
python3 -I quickstart.py verify &&
python3 -I quickstart.py setup
```

Expect `Verified` and a `Source` path. Open the printed source folder to review `README.md`, `SECURITY.md` and `review_demo/`. **Stay in the downloads folder** for step 3. The helper creates another fresh copy for the demo and runs the host check there.

<details>
<summary><strong>Ask AI · Prepare my Linux VM</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
I'm on OC Labs GDN RC11, step 2.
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

Release 0.4.5rc11. Quickstart
1.1 uses RC11 only.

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
0bf43880fdc62d2ea717b7ce612305e6f136cee92bc9590ff998640d1566a8e5  GDN_0.4.5rc11_source.zip
569128e534bb522fe0e7437571e5e131f3282efc761f73c99f35d58abf7f1769  quickstart.py
SUMS

2. Prepare the demo environment

> Use a disposable Linux VM. GDN executes code with your permissions. Read the safety policy and the verified release’s SECURITY.md before execution. You are responsible for isolation even when the host check passes.

- Use a non-root account, Python 3.11+, Git and util-linux /usr/bin/unshare with working unprivileged user and PID namespaces.
- Prepare dependencies first. Remove credentials and sensitive mounts, restrict networking to loopback and enforce external CPU, memory, disk and process limits.
- Copy both files to an empty writable folder in the VM. Repeat the checksum block there before continuing.

Review quickstart.py, then run these commands in the folder containing both files.

python3 -I quickstart.py verify &&
python3 -I quickstart.py setup

Expect Verified and a Source path. Open the printed source folder to review README.md, SECURITY.md and review_demo/. Stay in the downloads folder for step 3. The helper creates another fresh copy for the demo and runs the host check there.
```

</details>

## 3. Run the scripted demo

Review the example first. Use `--trust-job` only if you approve running the job and its candidate code in this VM. You keep the decision to publish.

```sh
python3 -I quickstart.py demo --trust-job
```

### Read the result

The helper prints both verdicts and ends with `CHECKS_PASSED`. Keep the `Candidate` and `Evidence` paths and save the printed `SHA-256` separately from the VM.

| Fix | Checks | Scripted review |
| --- | --- | --- |
| 1 | 2 of 2 pass | **REJECT** · Allows `True` as a batch size. |
| 2 | 2 of 2 pass | **ACCEPT** · Rejects `True` and keeps the last partial batch. |

**The first rejection is expected.** Both fixes pass the tests. Only the second satisfies the reviewer. [See the example](../README.md#a-bug-both-tests-missed) · [RC11 sample record](demo-result.json)

<details>
<summary><strong>Ask AI · Run and understand the demo</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
I'm on OC Labs GDN RC11, step 3.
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

Release 0.4.5rc11. Quickstart
1.1 uses RC11 only.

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

Use the folder containing the verified RC11 ZIP and helper. The helper checks the host.
Never reuse an existing job path. If interrupted, preserve the journal and reconcile the process before continuing.

3. Run the scripted demo

Review the example first. Use --trust-job only if you approve running the job and its candidate code in this VM. You keep the decision to publish.

python3 -I quickstart.py demo --trust-job

Read the result

The helper prints both verdicts and ends with CHECKS_PASSED. Keep the Candidate and Evidence paths and save the printed SHA-256 separately from the VM.

| Fix | Checks | Scripted review |
| --- | --- | --- |
| 1 | 2 of 2 pass | REJECT · Allows True as a batch size. |
| 2 | 2 of 2 pass | ACCEPT · Rejects True and keeps the last partial batch. |

The first rejection is expected. Both fixes pass the tests. Only the second satisfies the reviewer. See the example · RC11 sample record
```

</details>

## Audit the evidence

Use a separate clean environment that has never run the job or untrusted code. Verify its own RC11 source using steps 1 and 2. Copy the bundle there and retrieve the digest you saved separately. From the clean source root, replace both placeholders below.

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
I'm checking OC Labs GDN RC11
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

Release 0.4.5rc11. Quickstart
1.1 uses RC11 only.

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

Use the SHA-256 printed by the RC11 helper for the bundle.

Audit the evidence

Use a separate clean environment that has never run the job or untrusted code. Verify its own RC11 source using steps 1 and 2. Copy the bundle there and retrieve the digest you saved separately. From the clean source root, replace both placeholders below.

python3 -E -s -B -m gdn_agent audit \
  --bundle /path/to/copied-bundle \
  --expected-digest YOUR_RETAINED_SHA256

AUDIT_CONSISTENT means the evidence passed consistency checks against that digest. Inspect the change and its tests yourself before deciding whether to use it.
```

</details>

## Install the Python command

<details>
<summary><strong>Optional · Install the RC11 wheel in a virtual environment</strong></summary>

For a persistent `gdn` command, download the [RC11 wheel](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/gdn_standalone-0.4.5rc11-py3-none-any.whl) on the connected computer. Verify it there and again after transfer to the prepared VM from step 2.

```sh
sha256sum -c <<'SUMS'
9a6362703fcc8fedfd4ec03b148a2a0422d2e020e37396cb6c573c09b20543d7  gdn_standalone-0.4.5rc11-py3-none-any.whl
SUMS
```

Continue only after `OK`. Review the package. Use a clean directory containing the wheel, with Python’s `venv` and pip available and no existing `gdn-venv` folder.

```sh
python3 -m venv gdn-venv &&
. gdn-venv/bin/activate &&
python -m pip install --no-index --no-deps \
  ./gdn_standalone-0.4.5rc11-py3-none-any.whl &&
gdn --version &&
gdn doctor
```

Expect `0.4.5rc11` and `PARTIAL_PREFLIGHT_PASSED`. The command is available while the environment is active. For real jobs, read `docs/operator-guide.md` in the verified source and review your profiles and workers. External providers may charge for inference.

</details>

<details>
<summary><strong>Ask AI · Do I need the wheel?</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
I'm trying the optional OC Labs
GDN RC11 wheel. Ask whether I
need it. If so, walk me through
verification and offline
installation in a disposable
Linux VM, one step at a time.

Guide me one step at a time.
Tell me what to expect and wait
for my reply. Don't run commands
or skip any checks. Keep private
details out of chat.

Release 0.4.5rc11. Quickstart
1.1 uses RC11 only.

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

Optional · Install the RC11 wheel in a virtual environment

For a persistent gdn command, download the RC11 wheel (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/gdn_standalone-0.4.5rc11-py3-none-any.whl) on the connected computer. Verify it there and again after transfer to the prepared VM from step 2.

sha256sum -c <<'SUMS'
9a6362703fcc8fedfd4ec03b148a2a0422d2e020e37396cb6c573c09b20543d7  gdn_standalone-0.4.5rc11-py3-none-any.whl
SUMS

Continue only after OK. Review the package. Use a clean directory containing the wheel, with Python’s venv and pip available and no existing gdn-venv folder.

python3 -m venv gdn-venv &&
. gdn-venv/bin/activate &&
python -m pip install --no-index --no-deps \
  ./gdn_standalone-0.4.5rc11-py3-none-any.whl &&
gdn --version &&
gdn doctor

Expect 0.4.5rc11 and PARTIAL_PREFLIGHT_PASSED. The command is available while the environment is active. For real jobs, read docs/operator-guide.md in the verified source and review your profiles and workers. External providers may charge for inference.
```

</details>

## If a step stops

| Symptom | Next step |
| --- | --- |
| Wrong version or hash | Stop and get the named RC11 files again. Keep RC11 and RC12 in separate folders. |
| Host check blocked | Check Python, Git and namespace support. Keep the VM restrictions in place and stay non-root. |
| Interrupted job | Preserve the journal and reconcile the original process. Never retry automatically or reuse a job path. |
| Different verdict | Retain the original evidence. [Report a sanitised result](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1). Keep security concerns and private data out of public issues. |

<details>
<summary><strong>Ask AI · Help me with this error</strong></summary>

Copy the message below and paste it into your AI assistant. Keep private files and passwords out of chat.

```text
I'm stuck installing OC Labs GDN
RC11. Ask which step failed and
for a redacted message. Explain
one safe next step. Do not retry
an interrupted job or bypass
checks.

Guide me one step at a time.
Tell me what to expect and wait
for my reply. Don't run commands
or skip any checks. Keep private
details out of chat.

Release 0.4.5rc11. Quickstart
1.1 uses RC11 only.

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
| Wrong version or hash | Stop and get the named RC11 files again. Keep RC11 and RC12 in separate folders. |
| Host check blocked | Check Python, Git and namespace support. Keep the VM restrictions in place and stay non-root. |
| Interrupted job | Preserve the journal and reconcile the original process. Never retry automatically or reuse a job path. |
| Different verdict | Retain the original evidence. Report a sanitised result (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1). Keep security concerns and private data out of public issues. |
```

</details>

[GDN home](../README.md) · [RC11 release notes](../GDN_0.4.5rc11_RELEASE_NOTES.md) · [Install RC12](quickstart-rc12.md)
