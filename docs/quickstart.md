# Run your first GDN check

**OC Labs · Quickstart 1.1 for GDN Phase One v0.4.5rc11**

The example repairs a function that drops the last batch when it is smaller than the requested size. A separate scripted reviewer catches a regression that both tests miss. The demo runs offline with Python 3.11 or newer. It needs no model, account, API key or pip installation. To see the outcome without running code, [open the walkthrough](../README.md#a-bug-both-tests-missed).

## 1. Get two files

On a connected preparation machine, save the [release source ZIP](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_source.zip) and [quickstart.py](../quickstart.py) in the same folder. On the script page, choose **Download raw file**. Keep the original filenames and leave the ZIP packed.

Alternatively, run this block in an empty directory on the preparation machine.

```sh
curl -fLO https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_source.zip
curl -fLO https://raw.githubusercontent.com/timothyanderson096-ocdealcheck/gdn-standalone/main/quickstart.py
```

Review the helper and compare the source hash with the published [checksums](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/GDN_0.4.5rc11_SHA256SUMS.txt). The helper checks the pinned SHA-256 before each extraction. It uses local files only.

```sh
python3 -I quickstart.py verify
```

## 2. Prepare the demo environment

Read the [security requirements](../SECURITY.md). Use a reviewed, disposable Linux VM as an ordinary user with Python 3.11 or newer, Git, util-linux `/usr/bin/unshare`, and working unprivileged user and PID namespaces. Prepare dependencies first. Remove credentials and sensitive mounts, apply external CPU, memory, process and disk limits, and block networking beyond loopback. GDN executes code as the current user. Its host checks cannot certify isolation.

Copy both files into an empty writable folder in the VM. From that folder, you can inspect the release before running it.

```sh
python3 -I quickstart.py setup
```

This extracts a fresh source copy and prints its location. Review its README, SECURITY.md and the `review_demo` directory. For later use, run `python3 -m gdn_agent --help` from the printed source directory. You can also [install the wheel](#install-the-python-command).

## 3. Run the scripted demo

From the folder containing both downloads, run the following command once you approve the executable example. The `--trust-job` flag authorises execution of the reviewed job inputs and candidate code. Publication still requires a human decision.

```sh
python3 -I quickstart.py demo --trust-job
```

The helper verifies the ZIP again, creates a fresh directory, checks the host and runs the released engine. Each run has its own workspace. Use `--work-dir /path/to/existing-directory` to choose a different writable parent or `--archive /path/to/file.zip` for a ZIP stored elsewhere.

### Read the result

The sample below shows the two verdicts from a successful run. The first patch lets Python treat `True` as a batch size. The second keeps the last partial batch and restores strict validation.

```text
Fix 1      2/2 checks passed    Review REJECT
           bool is a subclass of int, so this permits True as a batch size.
Fix 2      2/2 checks passed    Review ACCEPT
Result     CHECKS_PASSED. Human review required. Publication disabled.
```

Look for the paths to the proposed file and evidence. Retain the displayed evidence SHA-256 separately from the VM. The [sample record](demo-result.json) shows the checks and reviews from an internal run. A second clean extraction on that same machine checked six records and seven worker receipts. The sample also shows refusals for a wrong digest, a reused job path and missing authorisation.

For independent review, transfer the evidence bundle to a separate clean environment with its own hash-verified RC11 installation. Use a system that has never executed the job or untrusted code. From that clean source root, supply the copied bundle path and the digest you retained separately.

```sh
python3 -m gdn_agent audit --bundle /path/to/copied-bundle --expected-digest YOUR_RETAINED_SHA256
```

`AUDIT_CONSISTENT` means the recorded evidence matches the supplied digest. Check the actual change yourself before deciding whether to use it.

## Install the Python command

If you prefer an installed `gdn` command, download the [official Python wheel](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/v0.4.5rc11/gdn_standalone-0.4.5rc11-py3-none-any.whl) and verify its checksum. On the prepared Linux VM, from a directory with the wheel and no existing `gdn-venv` folder, run the following. Python’s venv and pip support must be available.

```sh
python3 -m venv gdn-venv
. gdn-venv/bin/activate
python -m pip install --no-index --no-deps ./gdn_standalone-0.4.5rc11-py3-none-any.whl
gdn --version
gdn doctor
```

Expect `0.4.5rc11`. A bare `doctor` checks the host only. For real jobs follow the source package’s operator guide and supply reviewed profiles and workers. External providers may charge separately.

## If a step stops

| Message | Action |
|---|---|
| Missing archive or checksum mismatch | Download the named release ZIP again. GitHub’s repository snapshot has different contents. |
| Host check blocked | Review Git, Python and unprivileged namespace support in the disposable VM. Keep the non-root account and isolation controls. |
| Interrupted or uncertain job | Reconcile the original process and journal before attempting another job. Preserve the evidence. |
| Unexpected verdict | Keep the output and record a [sanitised report](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1). |

[Back to GDN](../README.md)
