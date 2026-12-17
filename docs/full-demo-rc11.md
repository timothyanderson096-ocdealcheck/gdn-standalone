# GDN RC11 · Full demo for AI

**Using the Linux preview (.ova)?** [Copy the Virtual Preview prompt instead](full-demo-virtual.md). Select RC11 on its home screen.

**Copy the whole block below** and paste it into your AI assistant once. It covers the download, setup, example, expected results, evidence check, optional installation and troubleshooting.

Prefer to follow the steps yourself? [Open the RC11 guide](quickstart.md) · [Switch to RC12](full-demo-rc12.md)

```text
Help me try OC Labs GDN RC11 (0.4.5rc11).
I have pasted the whole guide so I only need to do this once.

First ask which device and operating system I use. Wait for my reply.
Offer to explain the example without installation, or guide me through
the demo if I have a suitable disposable Linux virtual machine.
Explain one step at a time. Say what I should see, then wait for me.
Use only this release. Do not run anything or change my system.
Keep every safety and file check. Stop on an error or mismatch.
Ask for redacted messages only. No passwords, API keys or private files.
Do not assume a check passed. Nothing here authorises publication.

WHAT THE DEMO SHOWS
Split five items into pairs. The original code loses the fifth item.
The first fix keeps it but accepts True as a batch size. In Python,
bool is a subclass of int. A scripted reviewer catches what both
tests miss. The second fix keeps the fifth item and rejects True.
The expected review sequence is REJECT then ACCEPT.
This example runs offline with no AI model, pip install or API key.

BEFORE YOU START
Use Python 3.11+, Git and a disposable, non-root Linux VM.
Verify the source and read the safety requirements before execution.
The source demo is the main route. The wheel is optional.
Use Quickstart 1.1 with the matching RC11 archive only.
Official release: https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc11

1. Get two files

Download the RC11 source ZIP (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_source.zip) and quickstart.py (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/blob/08a55f62cdca96d5ad48353fb520bbdd6bc2017a/quickstart.py) (choose Download raw file). Use an empty folder on a connected computer. Keep the original filenames and leave the ZIP packed. Skip GitHub’s Code menu and automatic archives.

Run this in that folder on Linux. Compare with the release checksums (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_SHA256SUMS.txt) for the ZIP. The second line checks the pinned helper.

sha256sum -c <<'SUMS'
0bf43880fdc62d2ea717b7ce612305e6f136cee92bc9590ff998640d1566a8e5  GDN_0.4.5rc11_source.zip
569128e534bb522fe0e7437571e5e131f3282efc761f73c99f35d58abf7f1769  quickstart.py
SUMS

Expect OK for each file. Stop on any mismatch. A matching hash confirms the file contents only.

2. Prepare the demo environment

Use a disposable Linux VM. GDN executes code with your permissions. Read the safety policy (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/blob/main/SECURITY.md) and the verified release’s SECURITY.md before execution. You are responsible for isolation even when the host check passes.

- Use a non-root account, Python 3.11+, Git and util-linux /usr/bin/unshare with working unprivileged user and PID namespaces.
- Prepare dependencies first. Remove credentials and sensitive mounts, restrict networking to loopback and enforce external CPU, memory, disk and process limits.
- Copy both files to an empty writable folder in the VM. Repeat the checksum block there before continuing.

Review quickstart.py, then run these commands in the folder containing both files.

python3 -I quickstart.py verify &&
python3 -I quickstart.py setup

Expect Verified and a Source path. Open the printed source folder to review README.md, SECURITY.md and review_demo/. Stay in the downloads folder for step 3. The helper creates another fresh copy for the demo and runs the host check there.

3. Run the scripted demo

Review the example first. Use --trust-job only if you approve running the job and its candidate code in this VM. You keep the decision to publish.

python3 -I quickstart.py demo --trust-job

Read the result

The helper prints both verdicts and ends with CHECKS_PASSED. Keep the Candidate and Evidence paths and save the printed SHA-256 separately from the VM.

| Fix | Checks | Scripted review |
| --- | --- | --- |
| 1 | 2 of 2 pass | REJECT · Allows True as a batch size. |
| 2 | 2 of 2 pass | ACCEPT · Rejects True and keeps the last partial batch. |

The first rejection is expected. Both fixes pass the tests. Only the second satisfies the reviewer. See the example (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/blob/main/README.md#a-bug-both-tests-missed) · RC11 sample record (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/blob/main/docs/demo-result.json)

Audit the evidence

Use a separate clean environment that has never run the job or untrusted code. Verify its own RC11 source using steps 1 and 2. Copy the bundle there and retrieve the digest you saved separately. From the clean source root, replace both placeholders below.

python3 -E -s -B -m gdn_agent audit \
  --bundle /path/to/copied-bundle \
  --expected-digest YOUR_RETAINED_SHA256

AUDIT_CONSISTENT means the evidence passed consistency checks against that digest. Inspect the change and its tests yourself before deciding whether to use it.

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

If a step stops

| Symptom | Next step |
| --- | --- |
| Wrong version or hash | Stop and get the named RC11 files again. Keep RC11 and RC12 in separate folders. |
| Host check blocked | Check Python, Git and namespace support. Keep the VM restrictions in place and stay non-root. |
| Interrupted job | Preserve the journal and reconcile the original process. Never retry automatically or reuse a job path. |
| Different verdict | Retain the original evidence. Report a sanitised result (https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1). Keep security concerns and private data out of public issues. |
```

[Back to GDN](../README.md)
