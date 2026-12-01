// PHP 8.3 reale compilato in WebAssembly (@php-wasm/web).
import { loadWebRuntime } from '@php-wasm/web';
import { PHP, setPhpIniEntries } from '@php-wasm/universal';
import { lockDownWorkerGlobals } from '../lockdown.js';

let php = null;

const HARNESS = `<?php
function check($nome, $cond, $msg = 'condizione falsa') {
  echo "##TEST|" . ($cond ? "OK" : "FAIL") . "|" . $nome . "|" . ($cond ? "" : str_replace(["\\n", "|"], ["\\\\n", "/"], (string)$msg)) . "\\n";
}
function __pc_same($a, $b) {
  // 5 e 5.0 valgono uguale; decimali con tolleranza; array confrontati elemento per elemento
  if ((is_int($a) || is_float($a)) && (is_int($b) || is_float($b))) return abs($a - $b) <= 1e-9 * max(1, abs($a), abs($b));
  if (is_array($a) && is_array($b)) {
    if (count($a) !== count($b) || array_keys($a) !== array_keys($b)) return false;
    foreach ($a as $k => $v) { if (!__pc_same($v, $b[$k])) return false; }
    return true;
  }
  return $a === $b;
}
function eq($nome, $ottenuto, $atteso) {
  check($nome, __pc_same($ottenuto, $atteso), "atteso " . var_export($atteso, true) . ", ottenuto " . var_export($ottenuto, true));
}
function __pc_err($e, $file) {
  $line = $e->getLine();
  if ($e->getFile() !== $file) { foreach ($e->getTrace() as $t) { if (($t['file'] ?? '') === $file) { $line = $t['line']; break; } } }
  echo "\\n##ERROR|" . get_class($e) . "|" . ($e->getFile() === $file || $line !== $e->getLine() ? $line : 0) . "|" . str_replace(["\\n", "|"], [" ", "/"], $e->getMessage()) . "\\n";
}
$__pc_mode = file_get_contents('/pc/mode');
ob_start();
$__pc_fail = false;
try { include '/pc/main.php'; } catch (Throwable $e) { $__pc_fail = true; $OUTPUT = ob_get_clean(); echo $OUTPUT; __pc_err($e, '/pc/main.php'); }
if (!$__pc_fail) {
  $OUTPUT = ob_get_clean();
  echo $OUTPUT;
  if ($__pc_mode === 'test') {
    if ($OUTPUT !== '' && substr($OUTPUT, -1) !== "\\n") echo "\\n";
    try { include '/pc/test.php'; } catch (Throwable $e) { echo "\\n##TESTERROR|" . get_class($e) . "|" . str_replace(["\\n", "|"], [" ", "/"], $e->getMessage()) . "\\n"; }
  }
}
`;

self.onmessage = async (e) => {
  const m = e.data;
  if (m.type === 'init') {
    try {
      self.postMessage({ type: 'status', text: 'Carico PHP…', progress: 0.1 });
      php = new PHP(await loadWebRuntime('8.3', { emscriptenOptions: { processId: 1 } }));
      await setPhpIniEntries(php, { display_errors: 'stderr', html_errors: '0', error_reporting: String(32767), log_errors: '0', allow_url_fopen: '0', allow_url_include: '0' });
      php.mkdir('/pc');
      php.writeFile('/pc/run.php', HARNESS);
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
    php.writeFile('/pc/main.php', code);
    php.writeFile('/pc/test.php', '<?php\n' + (tests || '').replace(/^\s*<\?php\s*/, ''));
    php.writeFile('/pc/mode', mode === 'test' && tests ? 'test' : 'run');
    let r;
    try {
      r = await php.run({ scriptPath: '/pc/run.php' });
    } catch (err) {
      const msg = String(err.message || err);
      result = { stdout: '', error: { type: 'Fatal', message: msg.split('=== Stdout')[0].trim(), text: msg } };
      self.postMessage({ type: 'result', id: m.id, result });
      return;
    }
    const lines = r.text.split('\n');
    const keep = [];
    result = { stdout: '', stderr: (r.errors || '').replace(/^PHP /gm, '') };
    for (const ln of lines) {
      const em = ln.match(/^##ERROR\|([^|]*)\|(\d+)\|(.*)$/);
      const tm = ln.match(/^##TESTERROR\|([^|]*)\|(.*)$/);
      if (em) {
        const err = { type: em[1], message: em[3], line: Number(em[2]) || null, text: `${em[1]}: ${em[3]}${Number(em[2]) ? ` (riga ${em[2]})` : ''}` };
        if (em[1] === 'ParseError') result.compileError = err;
        else result.error = err;
      } else if (tm) result.error = { type: tm[1], message: tm[2], inTests: true, text: `${tm[1]}: ${tm[2]}` };
      else keep.push(ln);
    }
    // gli avvisi (warning) sono mostrati, ma riferiti al file dell'utente
    result.stderr = result.stderr.replace(/\/pc\/main\.php/g, 'main.php');
    result.stdout = keep.join('\n').replace(/\n+$/, '\n');
    if (result.stdout === '\n') result.stdout = '';
  } catch (err) {
    result = { stdout: '', error: { message: String(err && err.message || err) } };
  }
  self.postMessage({ type: 'result', id: m.id, result });
};
