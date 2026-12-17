# RC12 Workbench

[Download GDN-RC12.html](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/rc12-workbench-1/GDN-RC12.html) · [Checksums](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/rc12-workbench-1/SHA256SUMS.txt) · [Release](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/rc12-workbench-1)

One file runs the public GDN 0.4.5rc12 engine in a temporary Linux guest inside a desktop browser. Start with Chrome or Chromium. WebAssembly, JavaScript, Web Workers, local files and downloads must be enabled. Allow at least 1 GB of free memory. Try a small task before sharing the application with a class.

## First run

1. Save **GDN-RC12.html** from the release. If you prefer an archive, extract **GDN-RC12.zip** to get the same file. Compare the SHA-256 of the file you downloaded with the matching entry in **SHA256SUMS.txt**. Stop if they differ.
2. Open the saved HTML file with your desktop browser. You should see **Check a Python fix**. If you see source code, check that you opened the saved HTML in a browser.
3. Choose **Run example** and leave this tab in front. The example has a preset repair and review. It needs no internet connection, model, terminal or system installation.
4. Expect **Both checks passed**. The original returns 30 for three minutes. The repair returns 180. Zero stays zero. Inspect the result and save the ZIP before leaving.
5. For help, use the yellow **Copy whole guide for AI** button. If your browser blocks copying, select the text in the copy window. Each project step also has a help prompt.

<details>
<summary>Copy this into your assistant if the file will not open</summary>

```text
Help me open OC Labs GDN RC12 Workbench on my computer.
First ask which system and browser I have and what filename I see.
Give one step at a time. Check the named HTML release asset or extract
the ZIP, verify its matching SHA-256 and use a desktop browser.
Do not request code, passwords or API keys. Respect university policy.
If local HTML, workers or WebAssembly are blocked, help me describe
the issue to campus IT. Do not tell me to disable security controls.
```

</details>

<details>
<summary>How to check your download on Windows, Mac or Linux</summary>

A SHA-256 is a fingerprint of a file. Check it before opening the application. Use the row for the file you saved. If your browser added a number such as (1), use the actual name in the command. If you chose the ZIP, check that file before extracting it.

| File | SHA-256 for Workbench 1 |
| --- | --- |
| `GDN-RC12.html` | `3e451843718059f38b93676dc12fa2ee4625d16f16c31f474cc9060c065ab7a0` |
| `GDN-RC12.zip` | `337afcab97730fc9dffe529e965d49df77568b245951d222f5b09f301c65a36c` |

Open a terminal in the folder where you saved the file. Copy the single command for your system. Substitute `GDN-RC12.zip` for `GDN-RC12.html` if you downloaded the ZIP.

**Windows PowerShell**

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\GDN-RC12.html
```

**macOS Terminal**

```sh
shasum -a 256 GDN-RC12.html
```

**Linux Terminal**

```sh
sha256sum GDN-RC12.html
```

Compare all 64 letters and numbers. Uppercase and lowercase are equivalent. If anything differs, stop and download a fresh copy from the release. The command only reads the file.

</details>

## Check a change in your own project

Choose **Use my project**. Pick ChatGPT, Claude, Gemini, Other or No assistant. ChatGPT is the initial choice. The links open a new tab. You choose what to paste. The workbench has no provider account connection and makes zero model calls. Account terms and usage limits depend on the chat you open.

1. Choose a trusted Python module or paste its code. Describe one change. Add up to seven supporting modules from the same folder. Only the main file may change.
2. Review all files for secrets and permission to share. **Copy fix prompt** includes the task, main file and supporting code. Paste it into your chosen chat. Paste the complete reply back and select **Fill from reply**. You can always fill in the fields yourself.
3. Check the expected values against your requirements. Pick a top-level function with positional inputs and JSON-compatible return values. Example inputs `[2,3]` call a function with two arguments. For one list argument use `[[2,3]]`. The original must return a wrong value on the first case and a correct value on the second. Both cases must pass on the proposed file. A crash does not count as reproducing the wrong value.
4. Read both files. For a second opinion, use **Copy review prompt** in a fresh chat. This includes code and examples. Enter a human review decision and a reason. GDN records your entry. It cannot verify reviewer identity or independence. Changing inputs clears the decision.
5. Only confirm and run code you understand and trust. Even rejected code runs during verification. The browser uses temporary copies. Nothing edits your project, calls a provider, installs packages or publishes a change.
6. Save the evidence ZIP privately. After a successful run you can also save **proposed_** followed by the filename. Compare that file with your project and test broader cases before using it. Passing two checks and a recorded review leaves the decision with you.

## Limits and recovery

- One flat Python 3.13 project. Up to eight UTF-8 modules, each at most 400 lines and 32 KiB. Simple filenames such as `units.py` work. Use short examples with exact JSON results. No dependency installation, packages with subfolders, network access or live provider API. Use the [source guide](../docs/quickstart-rc12.md) for other workflows.
- Verification uses a fresh 512 MiB Debian guest, a non-root account, no network adapter or shared folders, process and file limits, and a ten-minute browser timer. The guest runs only in memory. Refresh, stop or close discards it. Use only reviewed, trusted code. The emulator and GDN are unsuitable for hostile input. Code can mislead tests. Read [security guidance](../SECURITY.md).
- A slow browser, background tab or low memory can interrupt a run. Keep the tab active, try the example in desktop Chrome and check **Technical result**. A blocked original usually means the examples, environment or function name need attention. A reviewer rejection stands even when both examples pass. Resolve it before another run.
- **Copy troubleshooting prompt** includes stage outcomes without source or log contents. Never share the evidence ZIP casually. It includes source, review notes, inputs and logs. Retain the displayed bundle SHA-256 separately. You can check the extracted `evidence` folder with RC12 `gdn audit --bundle evidence --expected-digest DIGEST` in a fresh trusted Linux environment. The audit checks evidence consistency. It cannot certify general correctness or provider identity.

## Desktop test record

On 17 December 2026, automated tests used the same downloaded HTML file and headless Chromium 141 on GitHub-hosted runners. Each test selected a two-file Python project, pasted a prepared response, confirmed the examples, recorded a decision and downloaded both the evidence and the proposed file. Browser networking was offline. The test observed no HTTP requests or page errors.

| Environment | Project check | Evidence ZIP | Job log |
| --- | --- | --- | --- |
| Windows Server 2025 · x64 | Passed | Saved | [Windows](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/actions/runs/50054568205/job/154310869978) |
| macOS 15 · Apple silicon | Passed | Saved | [Mac 15](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/actions/runs/50054568205/job/154310869890) |
| macOS 26 · Apple silicon | Passed | Saved | [Mac 26](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/actions/runs/50055581137/job/154312833112) |
| Ubuntu 24.04 · x64 | Passed | Saved | [Linux](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/actions/runs/50054568205/job/154310870151) |

The [build check](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/actions/runs/50054568205/job/154309336150) also extracted the ZIP and audited its contents with RC12 outside the browser. The build kit includes that test record. These results cover the tested file on the named runners. Speed and local browser policies vary.

**Use a Chromium desktop browser first.** A separate Firefox trial did not complete within 400 seconds. Safari and mobile execution have not been verified. The tests used prepared text to exercise the manual handoff. They did not use live ChatGPT, Claude or Gemini accounts.

## Implementation and rebuild

The guest verifies the packaged engine digest at build time and precompiles Python bytecode with the guest interpreter. No GDN engine sources are changed. A fixed adapter constructs a scoped profile, translates a supplied change to an exact-context patch and binds the manual review to both versions. It calls RC12's workflow preflight with a 90-second timeout to allow for CPU emulation, then uses the same supervisor entry points as `gdn run`. The run is limited to one attempt with two test cases. The saved evidence can be audited outside the browser.

On a fresh Debian 13 amd64 system with Python 3.11+, curl, ca-certificates, binutils and zstd, use the release **GDN-RC12-Build.zip** or the tagged source tree. For browser tests, install Python Playwright and its Chromium browser in a separate environment. You can select an existing Chromium executable with `CHROME_PATH`.

```sh
cd workbench
bash build.sh
python3 -u smoke.py | tee browser-test.log
python3 source_bundle.py
cd ..
sha256sum -c SHA256SUMS.txt
```

The builder reuses the pinned [Debian inputs](../virtual/README.md), adds SeaBIOS sources, and verifies the [v86_64](https://github.com/portlandhodl/v86_64) assets against pinned hashes. The build kit preserves those assets and the matching upstream source snapshot. Disk timestamps and test logs may vary between builds. Keep both source archives beside the application. The Debian tar includes the matching source package files, including Linux, BusyBox, Python and SeaBIOS. The app and build kit include third-party notices. All upstream licences continue to apply.
