// Runs in a dedicated worker. The emulator has no network adapter or shared folder.
'use strict';
const fail = error => postMessage({error: String(error).slice(0, 280)});
self.onunhandledrejection = event => fail(event.reason);
self.onmessage = ({data: {wasm, bios, video, kernel, ram, job}}) => {
  try {
    const encode = str => new TextEncoder().encode(str);
    const align = n => (n + 3) & ~3;
    function record(name, content, ino) {
      const filename = encode(name + '\0');
      const header = '070701' + [ino, ino ? 0o100444 : 0, 0, 0, 1, 0, content.length, 0, 0, 0, 0,
        filename.length, 0].map(x => x.toString(16).padStart(8, '0')).join('');
      const start = align(110 + filename.length);
      const part = new Uint8Array(start + align(content.length));
      part.set(encode(header));
      part.set(filename, 110);
      part.set(content, start);
      return part;
    }
    const input = record('job.json', encode(JSON.stringify(job)), 100007);
    const tail = record('TRAILER!!!', new Uint8Array(), 0);
    const offset = align(ram.byteLength);
    const image = new Uint8Array(offset + input.length + tail.length + 512);
    image.set(new Uint8Array(ram));
    image.set(input, offset);
    image.set(tail, offset + input.length);
    let line = '';
    const vm = new self.V86({
      wasm_fn: async env => (await WebAssembly.instantiate(wasm, env)).instance.exports,
      memory_size: 512 << 20, vga_memory_size: 4 << 20,
      bios: {buffer: bios}, vga_bios: {buffer: video},
      bzimage: {buffer: kernel}, initrd: {buffer: image.buffer},
      cmdline: 'console=ttyS0,115200n8 loglevel=4 noapic tsc=unstable mitigations=auto init=/init',
      net_device: {type: 'none'}, acpi: true, disable_keyboard: true, disable_mouse: true,
      disable_speaker: true, autostart: true
    });
    vm.add_listener('serial0-output-byte', byte => {
      if (byte === 10) {
        const text = line.trim();
        line = '';
        if (text.startsWith('GDN-STEP ')) postMessage({step: text.slice(9)});
        if (text.startsWith('GDN-RESULT ')) {
          try { postMessage({result: JSON.parse(text.slice(11))}); }
          catch (e) { fail('The evidence stream was interrupted. Try a new run.'); }
        }
        if (text.includes('Kernel panic') || text.includes('Initramfs unpacking failed'))
          fail('Linux could not start. Check the download and available memory.');
      } else if (line.length <= 2200000) line += String.fromCharCode(byte);
    });
  } catch (e) { fail(e); }
};
