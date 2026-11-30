// Esegue un programma WASI compilato (C/C++). Ha accesso solo a stdin/stdout/stderr:
// niente file del computer, niente rete.
import { File, OpenFile, WASI, ConsoleStdout, PreopenDirectory, WASIProcExit } from '@bjorn3/browser_wasi_shim';

self.onmessage = async (e) => {
  const { module, stdin } = e.data;
  let stdout = '';
  let stderr = '';
  const td = new TextDecoder();
  const LIMIT = 200000;
  const fds = [
    new OpenFile(new File(new TextEncoder().encode(stdin || ''))),
    new ConsoleStdout((b) => { if (stdout.length < LIMIT) stdout += td.decode(b, { stream: true }); }),
    new ConsoleStdout((b) => { if (stderr.length < LIMIT) stderr += td.decode(b, { stream: true }); }),
    new PreopenDirectory('/tmp', new Map()),
  ];
  const wasi = new WASI(['prog'], [], fds, { debug: false });
  let exitCode = 0;
  let error = null;
  try {
    const inst = await WebAssembly.instantiate(module, { wasi_snapshot_preview1: wasi.wasiImport });
    exitCode = wasi.start(inst);
  } catch (err) {
    if (err instanceof WASIProcExit) exitCode = err.code;
    else {
      const msg = String(err && err.message || err);
      error = { type: 'RuntimeError', message: msg, text: `Il programma si è interrotto: ${msg}` };
    }
  }
  if (stdout.length >= LIMIT) stdout += '\n[output troncato]';
  self.postMessage({ stdout, stderr, exitCode, error });
};
