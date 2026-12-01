// Go reale tramite l'interprete yaegi compilato in WebAssembly (vedi tools/go-wasm).
import { lockDownWorkerGlobals } from '../lockdown.js';

let ready = false;

function assemble(code, tests, mode) {
  if (mode !== 'test' || !tests) return code;
  const hasMain = /^func\s+main\s*\(\s*\)/m.test(code);
  let src = code.replace(/^func\s+main\s*\(\s*\)/m, 'func pcUserMain()');
  // Import aggiuntivi sulla stessa riga del package: i numeri di riga non cambiano.
  src = src.replace(/^package\s+main\b.*$/m, (l) => `${l}; import (pcfmt "fmt"; pcreflect "reflect"; pcstrings "strings"; pcpixel "pixel")`);
  return `${src}
var OUTPUT string
func check(nome string, cond bool, msg ...string) {
	m := "condizione falsa"
	if len(msg) > 0 { m = msg[0] }
	m = pcstrings.ReplaceAll(pcstrings.ReplaceAll(m, "\\n", "\\\\n"), "|", "/")
	if cond { pcfmt.Printf("##TEST|OK|%s|\\n", nome) } else { pcfmt.Printf("##TEST|FAIL|%s|%s\\n", nome, m) }
}
func pcSame(a, b interface{}) bool {
	fa, oka := a.(float64)
	fb, okb := b.(float64)
	if oka && okb {
		d := fa - fb
		if d < 0 { d = -d }
		m := 1.0
		if fa > m { m = fa } else if -fa > m { m = -fa }
		return d <= 1e-9*m
	}
	return pcreflect.DeepEqual(a, b)
}
func eq(nome string, ottenuto, atteso interface{}) {
	check(nome, pcSame(ottenuto, atteso), pcfmt.Sprintf("atteso %#v, ottenuto %#v", atteso, ottenuto))
}
func main() {
	${hasMain ? 'pcUserMain()' : ''}
	OUTPUT = pcpixel.Output()
	if len(OUTPUT) > 0 && !pcstrings.HasSuffix(OUTPUT, "\\n") { pcfmt.Println() }
	pcTests()
}
func pcTests() {
${tests}
}
`;
}

self.onmessage = async (e) => {
  const m = e.data;
  if (m.type === 'init') {
    try {
      self.postMessage({ type: 'status', text: 'Carico Go…', progress: 0.1 });
      await import(/* @vite-ignore */ m.base + 'runtimes/go/wasm_exec.js');
      const go = new self.Go();
      const url = m.base + 'runtimes/go/yaegi.wasm';
      let inst;
      try {
        inst = (await WebAssembly.instantiateStreaming(fetch(url), go.importObject)).instance;
      } catch {
        inst = (await WebAssembly.instantiate(await (await fetch(url)).arrayBuffer(), go.importObject)).instance;
      }
      go.run(inst);
      for (let i = 0; i < 100 && !self.goRun; i++) await new Promise((r) => setTimeout(r, 20));
      if (!self.goRun) throw new Error('interprete Go non avviato');
      lockDownWorkerGlobals();
      ready = true;
      self.postMessage({ type: 'ready', info: {} });
    } catch (err) {
      self.postMessage({ type: 'init-error', message: String(err && err.message || err) });
    }
    return;
  }
  if (m.type !== 'run' || !ready) return;
  const { code, tests, mode } = m.payload;
  const userLines = code.split('\n').length;
  let result;
  try {
    const r = self.goRun(assemble(code, tests, mode));
    result = { stdout: r.stdout || '', stderr: '' };
    const stderr = String(r.stderr || '');
    if (r.error) {
      const msg = String(r.error);
      const panic = stderr.match(/(\d+):(\d+): panic/);
      const pos = msg.match(/^(?:[\w./-]*:)?(\d+):(\d+): ([\s\S]*)$/);
      if (panic || !pos) {
        let line = panic ? Number(panic[1]) : null;
        const inTests = line != null && line > userLines;
        result.error = { type: 'panic', message: msg, line: inTests ? null : line, inTests, text: `panic: ${msg}${line && !inTests ? `\n    alla riga ${line}` : ''}` };
      } else {
        const line = Number(pos[1]);
        const inTests = line > userLines;
        result.compileError = { type: 'compile', message: pos[3], line: inTests ? null : line, inTests, text: `${inTests ? 'test' : 'main'}.go:${inTests ? line - userLines : line}:${pos[2]}: ${pos[3]}` };
      }
    } else if (stderr) result.stderr = stderr;
  } catch (err) {
    result = { stdout: '', error: { message: String(err && err.message || err) } };
  }
  self.postMessage({ type: 'result', id: m.id, result });
};
