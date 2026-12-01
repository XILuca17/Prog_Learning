// Python reale (CPython compilato in WebAssembly tramite Pyodide).
import { lockDownWorkerGlobals } from '../lockdown.js';

let py = null;

const HARNESS = String.raw`
import sys, io, traceback, json

def _pc_check(nome, cond, msg="condizione falsa"):
    ok = bool(cond)
    m = "" if ok else str(msg).replace("\n", "\\n").replace("|", "/")
    print(f"##TEST|{'OK' if ok else 'FAIL'}|{nome}|{m}")

def _pc_same(a, b):
    # confronto "elastico": decimali con tolleranza, liste e tuple equivalenti
    if isinstance(a, bool) or isinstance(b, bool):
        return a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return a == b or abs(a - b) <= 1e-9 * max(1.0, abs(a), abs(b))
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_pc_same(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_pc_same(a[k], b[k]) for k in a)
    try:
        return a == b
    except Exception:
        return False

def _pc_eq(nome, ottenuto, atteso):
    _pc_check(nome, _pc_same(ottenuto, atteso), f"atteso {atteso!r}, ottenuto {ottenuto!r}")

def _pc_format_exc(e, filename):
    tb = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == filename]
    line = tb[-1].lineno if tb else getattr(e, "lineno", None)
    if isinstance(e, SyntaxError) and e.filename == filename:
        line = e.lineno
    lines = ["Traceback (most recent call last):"] if tb else []
    for f in tb:
        lines.append(f'  File "{f.filename}", line {f.lineno}, in {f.name}')
        if f.line:
            lines.append("    " + f.line)
    lines.extend(traceback.format_exception_only(type(e), e))
    return {"type": type(e).__name__, "message": str(e), "line": line, "file": filename,
            "text": "\n".join(l.rstrip("\n") for l in lines)}

def _pc_run(code, tests, stdin):
    real_out, real_err, real_in = sys.stdout, sys.stderr, sys.stdin
    out, err = io.StringIO(), io.StringIO()
    g = {"__name__": "__main__"}
    res = {"error": None}
    sys.stdin = io.StringIO(stdin or "")
    sys.stdout, sys.stderr = out, err
    try:
        exec(compile(code, "main.py", "exec"), g)
    except SystemExit as e:
        if e.code not in (None, 0):
            res["exitCode"] = e.code if isinstance(e.code, int) else 1
    except BaseException as e:
        res["error"] = _pc_format_exc(e, "main.py")
    finally:
        sys.stdout, sys.stderr = real_out, real_err
    user_out = out.getvalue()
    test_out = ""
    if tests and res["error"] is None:
        tbuf = io.StringIO()
        g["OUTPUT"] = user_out
        g["check"] = _pc_check
        g["eq"] = _pc_eq
        sys.stdout = tbuf
        try:
            exec(compile(tests, "test.py", "exec"), g)
        except BaseException as e:
            res["testError"] = _pc_format_exc(e, "test.py")
        finally:
            sys.stdout = real_out
        test_out = tbuf.getvalue()
    sys.stdin = real_in
    res["stdout"] = user_out + ("\n" if test_out and user_out and not user_out.endswith("\n") else "") + test_out
    res["stderr"] = err.getvalue()
    return json.dumps(res)
`;

self.onmessage = async (e) => {
  const m = e.data;
  if (m.type === 'init') {
    try {
      self.postMessage({ type: 'status', text: 'Carico Python…', progress: 0.1 });
      const url = m.base + 'runtimes/pyodide/pyodide.mjs';
      const { loadPyodide } = await import(/* @vite-ignore */ url);
      py = await loadPyodide({ indexURL: m.base + 'runtimes/pyodide/' });
      py.runPython(HARNESS);
      // Limite prudente: nel browser lo stack è piccolo e una ricorsione infinita
      // manderebbe in crash l'interprete invece di dare un normale RecursionError.
      py.runPython('import sys; sys.setrecursionlimit(350)');
      lockDownWorkerGlobals();
      self.postMessage({ type: 'ready', info: { version: py.version } });
    } catch (err) {
      self.postMessage({ type: 'init-error', message: String(err && err.message || err) });
    }
    return;
  }
  if (m.type === 'run') {
    const { code, tests, stdin } = m.payload;
    let result;
    try {
      const fn = py.globals.get('_pc_run');
      const json = fn(code, m.payload.mode === 'test' ? tests || '' : '', stdin || '');
      fn.destroy();
      const r = JSON.parse(json);
      result = { stdout: r.stdout, stderr: r.stderr, exitCode: r.exitCode || 0 };
      if (r.error) {
        if (r.error.type === 'SyntaxError' || r.error.type === 'IndentationError' || r.error.type === 'TabError')
          result.compileError = r.error;
        else result.error = r.error;
      }
      if (r.testError) result.error = { ...r.testError, inTests: true };
    } catch (err) {
      const msg = String(err && err.message || err);
      const fatal = /fatally failed|Maximum call stack|RangeError/i.test(msg);
      result = {
        stdout: '',
        stderr: '',
        fatal,
        error: fatal
          ? { type: 'RecursionError', message: 'Il programma è andato troppo in profondità (ricorsione infinita?) e Python è stato riavviato.', text: msg.slice(0, 300) }
          : { message: msg },
      };
    }
    self.postMessage({ type: 'result', id: m.id, result });
  }
};
