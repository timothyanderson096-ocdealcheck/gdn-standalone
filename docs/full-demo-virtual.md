# GDN Virtual Preview · Full guide for AI

[**Download the OVA**](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/linux-preview-1/GDN-Virtual-Preview.ova) · [SHA-256](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/linux-preview-1/SHA256SUMS.txt)

**Want a guided start?** Copy the entire block using the copy icon or select the text manually. Paste it into your AI chat on your phone or computer. Your assistant will ask where you are up to. Keep the virtual machine offline.

[Follow the steps yourself](virtual-preview.md) · [I’m stuck](virtual-preview.md#stuck) · [I have a source ZIP instead](../README.md#choose-your-installation)

```text
Help me run OC Labs GDN Virtual Preview on my
computer. Ask what device and operating system I use,
whether I have VirtualBox and what I see now. If I
want to install from a source ZIP, direct me to the
matching RC12 or RC11 source guide instead. Start
where I am. Give me one action at a time, say what I
should see, then wait for my reply.

GDN-Virtual-Preview.ova contains Linux and one
scripted example for RC12 and RC11. It needs no
terminal, AI account or API key. Both releases passed
this example in QEMU. A full VirtualBox import and
boot still need desktop testing.

1. Check your computer
Use a 64-bit Intel or AMD PC with Oracle VirtualBox
installed. If you’re on a phone, keep this guide open
there and run the demo on your PC. If needed, use
Oracle’s download page for VirtualBox.
https://www.virtualbox.org/wiki/Downloads
Help me download GDN-Virtual-Preview.ova from here.
https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/linux-preview-1/GDN-Virtual-Preview.ova
Show me how to check SHA-256 locally. Stop on any
mismatch with the expected value at the end.

2. Import the file
Double-click GDN-Virtual-Preview.ova. If it doesn’t
open, choose Import in VirtualBox and select the file.
Review the settings, then choose Finish or Import.
Keep networking and shared folders off.

3. Run the demo
Select GDN Virtual Preview in VirtualBox and click
Start. When the missing-item screen appears, click
inside it. RC12 is selected. Press Enter to run it.
Allow a few minutes. Use I to inspect the example
first or an arrow key to select RC11 before running.

4. Understand the result
Both proposed fixes should pass two tests. The
scripted reviewer rejects the first because it lets
Python treat True as a batch size of 1. The second
keeps the positive-integer rule. CHECKS_PASSED means
the configured checks passed. Human review is still
required.

5. Inspect evidence and finish
From the result, press Enter for the exact code lines
and evidence IDs. Press Enter again to see the release
and system checks. Esc goes back one screen. Take a
screenshot before starting another run or shutting
down. Either clears the results. When the run is
finished, press Q twice to power off.

If anything goes wrong
Keep the error visible. Note the last step that
worked. Share only the error text or a cropped
screenshot with names, personal details and private
paths hidden.

If the screen is blank, ask how long it has been
blank. Suggest one reversible check at a time. Keep
networking and shared folders off. Do not ask me to
disable security controls, delete a machine or
reinstall anything. If the same check fails twice,
stop and summarise what to report to OC Labs.
Keep the demo offline. Do not ask for passwords,
private files or the OVA. If something fails, ask for
the exact error with personal details removed. Explain
any changes before I make them. Never assume a step
worked.

Expected OVA SHA-256 for this preview
93163ea5fed786cfd255a60188d65b7f97623e998d54de6f6518c4da5ba5789a
```
