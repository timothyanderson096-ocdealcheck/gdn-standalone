'use strict';
const $ = id => document.getElementById(id);
function decode(text) {
  if (Uint8Array.fromBase64) return Uint8Array.fromBase64(text);
  const out = new Uint8Array(text.length / 4 * 3 - (text.endsWith('==') ? 2 : text.endsWith('=') ? 1 : 0));
  for (let index = 0, n = 0; index < text.length; index += 262144) {
    const chunk = atob(text.slice(index, index + 262144));
    for (let i = 0; i < chunk.length; i++) out[n++] = chunk.charCodeAt(i);
  }
  return out;
}
function binary(name) { return decode($('bin-' + name).textContent); }
function launch(job, progress, finish) {
  let worker, url, timer, closed = false;
  const stop = () => {
    closed = true;
    clearTimeout(timer);
    if (worker) worker.terminate();
    if (url) URL.revokeObjectURL(url);
  };
  const end = reply => { if (!closed) { stop(); finish(reply); } };
  const fail = reason => end({status: 'STOPPED', reason: String(reason)});
  timer = setTimeout(() => fail('The ten-minute limit expired. Keep the tab in front or try a smaller task.'), 600000);
  setTimeout(() => {
    if (closed) return;
    try {
      if (!window.Worker || !window.WebAssembly) throw Error('This browser has no Web Workers or WebAssembly.');
      url = URL.createObjectURL(new Blob([binary('emulator')], {type: 'text/javascript'}));
      worker = new Worker(url);
      worker.onerror = event => fail(event.message || 'This browser blocked the local worker. Try desktop Chrome.');
      worker.onmessage = ({data}) => {
        if (data.error) fail(data.error);
        else if (data.step) progress(data.step);
        else if (data.result) end(data.result);
      };
      const inputs = {};
      for (const name of ['wasm', 'bios', 'video', 'kernel', 'ram']) inputs[name] = binary(name).buffer;
      worker.postMessage({...inputs, job}, Object.values(inputs));
      progress('boot');
    } catch (e) { fail(e.message); }
  }, 40);
  return stop;
}
