[![GDN Virtual Preview · Copy the whole guide for AI](../assets/virtual-guide.svg)](full-demo-virtual.md)

[GDN home](../README.md)  ·  [Full AI prompt](full-demo-virtual.md)  ·  [I’m stuck](#stuck)

# Start GDN Virtual Preview

**Already have `GDN-Virtual-Preview.ova` from OC Labs?** You have both releases and Linux in one file. Run a single scripted example offline, without a terminal, API key or AI account.

> **No preview file?** The public releases contain source ZIPs. [Start with RC12](quickstart-rc12.md), [repeat RC11](quickstart.md) or [see the example on your phone](../README.md#a-bug-both-tests-missed). The private preview is distributed separately.

**Want one step at a time?** Expand **Ask AI** under any step. Copy the text in the box and paste it into a chat on your phone or computer. Keep the demo offline. You only need to share the instructions.

## 1. Check your computer

Use a **64-bit Intel or AMD PC** with [Oracle VirtualBox](https://www.virtualbox.org/wiki/Downloads). You can keep this guide open on a phone. Run the demo on the PC.

Before importing, compare the file’s SHA-256 checksum with [the value below](#file-details). If you need help, use the prompt here. Stop if the values differ.

<details>
<summary><strong>Ask AI · Check my computer</strong></summary>

```text
Help me check whether I can run
GDN-Virtual-Preview.ova on a 64-bit Intel or AMD PC.
Ask what device I have and show me how to check the
processor and operating system. If I need VirtualBox,
point me to Oracle’s official download. Stop if my
device is unsuitable. Otherwise help me
check the file’s SHA-256 locally. Stop on a mismatch.
Expected SHA-256
f9486f59046f4700c37a4ceaec847df28397703907bbb96e7d7c0ff4a6c95a38
Give one plain-English step at a
time and wait for my reply. Do not request passwords,
private files or the OVA.
```

</details>

## 2. Import the file

Double-click **GDN-Virtual-Preview.ova**. If nothing opens, choose **Import** in VirtualBox and select the file. Review the settings and finish the import. Keep networking and shared folders off.

**Look for** GDN Virtual Preview in the list of machines.

<details>
<summary><strong>Ask AI · Help me import the OVA</strong></summary>

```text
Guide me through importing GDN-Virtual-Preview.ova
into Oracle VirtualBox on a compatible PC. Ask what I
see in VirtualBox. Stop if the OVA checksum differs
from the one below. Help me leave networking and
shared folders off. Linux is included. Stop before
starting the machine. Give one plain-English step at a
time and wait for my reply. Do not request passwords,
private files or the OVA.
Expected SHA-256
f9486f59046f4700c37a4ceaec847df28397703907bbb96e7d7c0ff4a6c95a38
```

</details>

## 3. Run the demo

Select **GDN Virtual Preview** and click **Start**. When you see five numbered items, click inside the window.

- **RC12** is selected by default. Press **Enter** to run.
- **RC11** is the original release. Press an arrow key to select it, then **Enter**.
- To inspect the example first, press **I**. Press **Esc** to go back.

Allow a few minutes. [If nothing appears, get help here](#stuck).

<details>
<summary><strong>Ask AI · Start RC12 or RC11</strong></summary>

```text
Help me start GDN Virtual Preview in VirtualBox. Ask
what is on screen. I should see five items and a
missing fifth item. RC12 is the default. Explain how
to focus the window and use Enter to run, I to inspect
code or an arrow key to switch to RC11. Wait for the
result. Give one plain-English step at a time and wait
for my reply. Do not request passwords, private files
or the OVA.
```

</details>

## 4. Read the result

The original code loses item five. Both fixes should restore it and pass both tests. The scripted reviewer checks one more rule.

| Fix | Expected review | Why |
| --- | --- | --- |
| 1 | `REJECT` | Python treats `True` as 1. This fix lets it through as a batch size. |
| 2 | `ACCEPT` | This fix requires a positive integer and rejects `True`. |

**Seeing the first rejection is expected.** `CHECKS_PASSED` means the configured checks passed. Human review is still required.

<details>
<summary><strong>Ask AI · Explain my result</strong></summary>

```text
Help me understand my GDN Virtual Preview result. Ask
what I see before interpreting it. In this scripted
example, both fixes should pass two tests, but the
first permits True as a batch size. Explain REJECT,
ACCEPT and CHECKS_PASSED in everyday language. If my
result differs, help me investigate it. This is not a
live AI evaluation. Give one plain-English step at a
time and wait for my reply. Do not request passwords,
private files or the OVA.
```

</details>

## 5. Inspect the evidence and finish

Press **Enter** on the results screen to see the exact code lines and evidence IDs. Press **Enter** again for the release and system checks. **Esc** takes you back one screen.

**Save a screenshot first** if you want a record. Starting another run or shutting down clears the results. Once the demo finishes, press **Q** twice to power off.

<details>
<summary><strong>Ask AI · Show me the evidence and help me finish</strong></summary>

```text
Help me inspect the evidence in GDN Virtual Preview.
Ask which screen I’m on. From the result, Enter opens
evidence and another Enter opens the checks. Esc goes
back. Remind me to capture anything I need before
another run or shutdown clears the results. When the
run finishes, guide me through pressing Q twice to
power off. Give one plain-English step at a time and
wait for my reply. Do not request passwords, private
files or the OVA.
```

</details>

## Stuck

Keep the message visible. Copy this prompt first. Share only the error text or a cropped screenshot with names, private paths and account details removed.

```text
I’m stuck using GDN-Virtual-Preview.ova in Oracle
VirtualBox. Ask what device and operating system I’m
using, the last step that worked and the exact error
or screen I see. If the screen is blank, ask how long
it has been blank. Suggest one reversible check at a
time. Keep networking and shared folders off. Do not
ask me to disable security controls, delete a machine
or reinstall anything. If the same check fails twice,
stop and summarise what to report to OC Labs. Give one
plain-English step at a time and wait for my reply. Do
not request passwords, private files or the OVA.
```

## File details

**GDN-Virtual-Preview.ova** · 2 virtual CPUs · 1 GiB memory · Offline scripted demo

Expected SHA-256 for the preview covered here

```text
f9486f59046f4700c37a4ceaec847df28397703907bbb96e7d7c0ff4a6c95a38
```

Both releases completed the example in QEMU. VirtualBox disk conversion passed. Import and startup in the VirtualBox desktop application still need testing.

[Back to installation options](../README.md#choose-your-installation)
