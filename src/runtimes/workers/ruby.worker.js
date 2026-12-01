// Ruby reale: CRuby 3.4 compilato in WebAssembly (ruby.wasm).
import { File, OpenFile, PreopenDirectory, WASI, ConsoleStdout } from '@bjorn3/browser_wasi_shim';
import { RubyVM } from '@ruby/wasm-wasi';
import { lockDownWorkerGlobals } from '../lockdown.js';

let module = null;

const HARNESS = `
require "stringio"
def check(nome, cond, msg = "condizione falsa")
  puts "##TEST|#{cond ? 'OK' : 'FAIL'}|#{nome}|#{cond ? '' : msg.to_s.gsub("\\n", "\\\\n").gsub("|", "/")}"
end
def __pc_same(a, b)
  if a.is_a?(Numeric) && b.is_a?(Numeric) && (a.is_a?(Float) || b.is_a?(Float))
    return (a - b).abs <= 1e-9 * [1.0, a.abs, b.abs].max
  end
  if a.is_a?(Array) && b.is_a?(Array)
    return a.size == b.size && a.zip(b).all? { |x, y| __pc_same(x, y) }
  end
  a == b
end
def eq(nome, ottenuto, atteso)
  check(nome, __pc_same(ottenuto, atteso), "atteso #{atteso.inspect}, ottenuto #{ottenuto.inspect}")
end
def __pc_line(e, file)
  if e.is_a?(SyntaxError)
    m = e.message.match(/#{Regexp.escape(file)}:(\\d+)/)
    return m && m[1].to_i
  end
  (e.backtrace_locations || []).each { |l| return l.lineno if l.path == file }
  nil
end
def __pc_run(code, tests, mode)
  real = $stdout
  buf = StringIO.new
  $stdout = buf
  err = nil
  begin
    TOPLEVEL_BINDING.eval(code, "main.rb", 1)
  rescue SystemExit
  rescue Exception => e
    err = e
  ensure
    $stdout = real
  end
  out = buf.string
  res = out.dup
  if err
    kind = err.is_a?(SyntaxError) ? "SYNTAX" : "ERROR"
    res << "\\n" unless res.empty? || res.end_with?("\\n")
    res << "##PCERR|#{kind}|#{err.class}|#{__pc_line(err, 'main.rb')}|#{err.message.gsub("\\n", " ").gsub("|", "/")}\\n"
  elsif mode == "test"
    tb = StringIO.new
    $stdout = tb
    begin
      TOPLEVEL_BINDING.local_variable_set(:__pc_out, out)
      Object.const_set(:OUTPUT, out) unless Object.const_defined?(:OUTPUT)
      TOPLEVEL_BINDING.eval(tests, "test.rb", 1)
    rescue Exception => e
      tb.puts "##PCERR|TEST|#{e.class}||#{e.message.gsub("\\n", " ").gsub("|", "/")}"
    ensure
      $stdout = real
    end
    res << "\\n" unless res.empty? || res.end_with?("\\n")
    res << tb.string
  end
  res
end
`;

self.onmessage = async (e) => {
  const m = e.data;
  if (m.type === 'init') {
    try {
      self.postMessage({ type: 'status', text: 'Carico Ruby…', progress: 0.1 });
      const resp = await fetch(m.base + 'runtimes/ruby/ruby+stdlib.wasm');
      module = await WebAssembly.compileStreaming(resp).catch(async () => WebAssembly.compile(await (await fetch(m.base + 'runtimes/ruby/ruby+stdlib.wasm')).arrayBuffer()));
      lockDownWorkerGlobals();
      self.postMessage({ type: 'ready', info: {} });
    } catch (err) {
      self.postMessage({ type: 'init-error', message: String(err && err.message || err) });
    }
    return;
  }
  if (m.type !== 'run') return;
  const { code, tests, mode } = m.payload;
  let result;
  try {
    // Una VM nuova a ogni esecuzione: nessuno stato rimane tra un tentativo e l'altro.
    let stderr = '';
    const fds = [
      new OpenFile(new File([])),
      ConsoleStdout.lineBuffered(() => {}),
      ConsoleStdout.lineBuffered((l) => (stderr += l + '\n')),
      new PreopenDirectory('/', new Map()),
    ];
    const wasi = new WASI([], [], fds, { debug: false });
    const { vm } = await RubyVM.instantiateModule({ module, wasip1: wasi });
    vm.eval(HARNESS);
    const lit = (s) => "'" + String(s).replace(/\\/g, '\\\\').replace(/'/g, "\\'") + "'.force_encoding('UTF-8')";
    const out = vm.eval(`__pc_run(${lit(code)}, ${lit(mode === 'test' ? tests || '' : '')}, ${lit(mode === 'test' && tests ? 'test' : 'run')})`).toString();
    const keep = [];
    result = { stdout: '', stderr };
    for (const ln of out.split('\n')) {
      const em = ln.match(/^##PCERR\|(\w+)\|([^|]*)\|(\d*)\|(.*)$/);
      if (!em) {
        keep.push(ln);
        continue;
      }
      const err = { type: em[2], message: em[4], line: em[3] ? Number(em[3]) : null, text: `${em[2]}: ${em[4]}` };
      if (em[1] === 'SYNTAX') result.compileError = err;
      else if (em[1] === 'TEST') result.error = { ...err, inTests: true };
      else result.error = err;
    }
    result.stdout = keep.join('\n');
  } catch (err) {
    result = { stdout: '', error: { message: String(err && err.message || err) } };
  }
  self.postMessage({ type: 'result', id: m.id, result });
};
