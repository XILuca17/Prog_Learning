#!/usr/bin/env python3
# Generatore dei mondi "un concetto per livello" (tutti i linguaggi tranne SQL, che ha il suo).
# Uso: python3 scripts/course/build.py <linguaggio>   → legge scripts/course/<linguaggio>.py e riscrive content/<linguaggio>
# Per Python verifica subito ogni livello in locale (soluzione passa, codice iniziale no, output dei "prevedi").
# Per tutti i linguaggi la verifica completa resta: npm run validate -- --worlds <linguaggio>
import contextlib, importlib.util, io, json, os, shutil, subprocess, sys

HERE = os.path.dirname(__file__)
LANG = sys.argv[1]
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', 'content', LANG))
spec = importlib.util.spec_from_file_location('course', os.path.join(HERE, f'{LANG}.py'))
course = importlib.util.module_from_spec(spec)
spec.loader.exec_module(course)
FENCE = course.FENCE  # es. 'python'
COMMENT = course.COMMENT  # es. '# scrivi qui'
TEST_FENCE = getattr(course, 'TEST_FENCE', FENCE)  # HTML/CSS: i test sono JavaScript


def py_run(code, tests):
    """Esegue come il gioco: codice dell'utente, poi i test con check/eq e OUTPUT. True se tutti OK."""
    results = []

    def check(nome, cond, msg='condizione falsa'):
        results.append(bool(cond))

    def eq(nome, a, b):
        same = a == b or (isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and abs(a - b) <= 1e-9 * max(1, abs(a), abs(b)))
        if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
            same = list(a) == list(b)
        results.append(bool(same))

    g = {'__name__': '__main__'}
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            exec(compile(code, 'main.py', 'exec'), g)
    except BaseException:
        return False, out.getvalue()
    if tests is None:
        return True, out.getvalue()
    g.update(OUTPUT=out.getvalue(), check=check, eq=eq)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(tests, 'test.py', 'exec'), g)
    except BaseException:
        return False, out.getvalue()
    return bool(results) and all(results), out.getvalue()


def harness(worker):
    """Il programma di test del gioco, preso dal worker (template JS: i \\\\ diventano \\)."""
    import re
    src = open(os.path.join(HERE, '..', '..', 'src', 'runtimes', 'workers', worker)).read()
    return re.search(r'const HARNESS = `(.*?)`;', src, re.S).group(1).replace('\\\\', '\\')


def parse_tests(out, tests):
    """stdout con le righe ##TEST → (ok, output del programma)."""
    lines = out.split('\n')
    prog = '\n'.join(l for l in lines if not l.startswith(('##TEST', '##ERROR', '##PCERR')))
    if any(l.startswith(('##ERROR', '##TESTERROR', '##PCERR')) for l in lines):
        return False, prog
    res = [l.split('|')[1] == 'OK' for l in lines if l.startswith('##TEST|')]
    return (bool(res) and all(res)) if tests is not None else True, prog


def cmd_run(code, tests):
    import tempfile
    d = tempfile.mkdtemp()
    try:
        if FENCE == 'php':
            h = harness('php.worker.js').replace('/pc/', d + '/')
            open(f'{d}/main.php', 'w').write(code)
            open(f'{d}/test.php', 'w').write('<?php\n' + (tests or ''))
            open(f'{d}/mode', 'w').write('test' if tests is not None else 'run')
            open(f'{d}/h.php', 'w').write(h)
            cmd = ['php', '-d', 'display_errors=stderr', f'{d}/h.php']
        else:  # ruby
            open(f'{d}/main.rb', 'w').write(code)
            open(f'{d}/test.rb', 'w').write(tests or '')
            mode = 'test' if tests is not None else 'run'
            open(f'{d}/h.rb', 'w').write('require "stringio"\n' + harness('ruby.worker.js') + f'\nprint __pc_run(File.read("{d}/main.rb"), File.read("{d}/test.rb"), "{mode}")\n')
            cmd = ['ruby', f'{d}/h.rb']
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
        if r.returncode:
            return False, r.stdout + r.stderr
        return parse_tests(r.stdout, tests)
    finally:
        shutil.rmtree(d)


GO_PIXEL = """package pixel

import (
	"bytes"
	"io"
	"os"
)

var r, w, _ = os.Pipe()
var real = os.Stdout
var buf bytes.Buffer
var done = make(chan bool)

func init() {
	os.Stdout = w
	go func() { io.Copy(&buf, r); done <- true }()
}

func Output() string {
	w.Close()
	<-done
	os.Stdout = real
	real.Write(buf.Bytes())
	return buf.String()
}
"""


def go_assemble(code, tests):
    """Come assemble() di go.worker.js (con il pacchetto pixel che cattura l'output)."""
    import re
    if tests is None:
        return code
    src = open(os.path.join(HERE, '..', '..', 'src', 'runtimes', 'workers', 'go.worker.js')).read()
    tpl = re.search(r'return `\$\{src\}(.*?)`;', src, re.S).group(1).replace('\\\\', '\\')
    has_main = re.search(r'^func\s+main\s*\(\s*\)', code, re.M)
    body = re.sub(r'^func\s+main\s*\(\s*\)', 'func pcUserMain()', code, count=1, flags=re.M)
    body = re.sub(r'^package\s+main\b.*$', lambda m: m.group(0) + '; import (pcfmt "fmt"; pcreflect "reflect"; pcstrings "strings"; pcpixel "pc/pixel")', body, count=1, flags=re.M)
    tpl = tpl.replace("${hasMain ? 'pcUserMain()' : ''}", 'pcUserMain()' if has_main else '').replace('${tests}', tests)
    return body + tpl


def go_run(code, tests):
    import tempfile
    d = tempfile.mkdtemp()
    try:
        os.makedirs(f'{d}/pixel')
        open(f'{d}/go.mod', 'w').write('module pc\n\ngo 1.22\n')
        open(f'{d}/pixel/pixel.go', 'w').write(GO_PIXEL)
        open(f'{d}/main.go', 'w').write(go_assemble(code, tests))
        r = subprocess.run(['go', 'run', '.'], cwd=d, capture_output=True, text=True, timeout=120)
        if r.returncode:
            return False, r.stdout + r.stderr
        return parse_tests(r.stdout, tests)
    finally:
        shutil.rmtree(d)


def loose(x):
    """Come il confronto elastico del gioco: spazi multipli contano come uno, righe vuote finali ignorate."""
    return '\n'.join(' '.join(l.split()) for l in x.replace('\r', '').strip('\n').split('\n')).strip()


def c_run(code, tests):
    """C/C++ con il clang di sistema e lo stesso preludio dei test di clang.worker.js."""
    import re, tempfile
    cpp = FENCE == 'cpp'
    src = open(os.path.join(HERE, '..', '..', 'src', 'runtimes', 'workers', 'clang.worker.js')).read()
    main = 'main.cpp' if cpp else 'main.c'
    d = tempfile.mkdtemp()
    try:
        open(f'{d}/{main}', 'w').write(code)
        entry = main
        if tests is not None:
            has_main = re.search(r'\bint\s+main\s*\(', code)
            tpl = re.search(r'const %s_PRELUDE = \(hasMain\) => `(.*?)`;' % ('CPP' if cpp else 'C'), src, re.S).group(1).replace('\\\\', '\\')
            tpl = re.sub(r"\$\{hasMain \? '([^']*)' : ''\}", lambda m: m.group(1) if has_main else '', tpl)
            flush = 'std::cout << std::flush; std::fflush(stdout);' if cpp else 'fflush(stdout);'
            entry = 'test.cpp' if cpp else 'test.c'
            open(f'{d}/{entry}', 'w').write(tpl + '\nint main(void) {\n' + (f'  pc_user_main(); {flush} printf("\\n");\n' if has_main else '') + tests + f'\n  {flush}\n  return 0;\n}}\n')
        flags = ['clang++', '-std=c++20', '-fno-exceptions'] if cpp else ['clang', '-std=c17']
        r = subprocess.run(flags + ['-O1', '-Wall', '-Wno-unused-function', '-Wno-unused-variable', entry, '-o', 'prog', '-lm'], cwd=d, capture_output=True, text=True)
        if r.returncode:
            return False, r.stderr
        try:
            r = subprocess.run([f'{d}/prog'], capture_output=True, text=True, errors='replace', timeout=10)
        except subprocess.TimeoutExpired:
            return False, 'tempo scaduto'
        if r.returncode:
            return False, r.stdout + r.stderr
        return parse_tests(r.stdout, tests)
    finally:
        shutil.rmtree(d)


RUNNER_LANGS = ('java', 'csharp', 'kotlin', 'swift', 'rust', 'bash')


def runner_run(code, tests):
    """Java, C#, Kotlin, Swift, Rust, Bash: tramite il runner locale (node runner/server.mjs --port 5178)."""
    import urllib.request
    lang = json.load(open(os.path.join(ROOT, 'world.json')))['runtime']
    body = json.dumps({'language': lang, 'code': code, 'tests': tests, 'mode': 'test' if tests is not None else 'run', 'timeoutMs': 15000}).encode()
    req = urllib.request.Request('http://localhost:5178/api/run', data=body, headers={'Content-Type': 'application/json'})
    r = json.load(urllib.request.urlopen(req, timeout=180))
    out = r.get('stdout') or ''
    if r.get('compileError') or r.get('error') or r.get('timedOut') or (r.get('exitCode') or 0):
        return False, out + json.dumps(r.get('compileError') or r.get('error') or r, ensure_ascii=False)[:400]
    return parse_tests(out, tests)


def run_many(jobs):
    """jobs = [(code, tests|None)] → [(ok, stdout)]. None se il linguaggio non ha verifica locale."""
    if FENCE == 'python':
        return [py_run(c, t) for c, t in jobs]
    if FENCE in ('javascript', 'typescript'):
        r = subprocess.run(['node', os.path.join(HERE, 'js-run.mjs')], input=json.dumps([{'code': c, 'tests': t, 'lang': FENCE} for c, t in jobs]), capture_output=True, text=True)
        if r.returncode:
            sys.exit('verifica JS fallita:\n' + r.stderr)
        return [(x['ok'], x.get('err') or (x['out'] + ('\n' if x['out'] else ''))) for x in json.loads(r.stdout)]
    if FENCE in ('php', 'ruby'):
        return [cmd_run(c, t) for c, t in jobs]
    lang = json.load(open(os.path.join(ROOT, 'world.json'))).get('runtime')
    if FENCE in ('go', 'c', 'cpp') or lang in RUNNER_LANGS:
        from concurrent.futures import ThreadPoolExecutor
        fn = runner_run if lang in RUNNER_LANGS else go_run if FENCE == 'go' else c_run
        with ThreadPoolExecutor(os.cpu_count() or 4) as ex:
            return list(ex.map(lambda j: fn(*j), jobs))
    return None


def block(code, lang=FENCE):
    return f'```{lang}\n{code.strip()}\n```'


def md(title, typ, xp, parts):
    out = [f'---\ntitle: "{title}"\ntype: {typ}\nxp: {xp}\n---\n']
    for head, body in parts:
        if body is not None:
            out.append(f'# {head}\n{body.strip()}\n')
    return '\n'.join(out)


def hints(h):
    return '\n'.join(f'{i + 1}. {x}' for i, x in enumerate(h))


def main():
    errors = []
    checks = []  # (codice, test, deve_passare, messaggio)
    predicts = []
    for si, sec in enumerate(course.S):
        if len(sec['levels']) < 5:
            errors.append(f's{si + 1}: servono almeno 5 livelli per sezione (il gioco lo richiede)')
        for L in sec['levels']:
            key = f"s{si + 1}/{L['id']}"
            if L.get('type') == 'predict':
                predicts.append(L)
                checks.append((L['code'], None, True, f'{key}: il programma da prevedere va in errore'))
            elif L.get('out') is not None:  # livello con «Output atteso» invece dei test
                checks.append((L['sol'], None, ('out', L['out']), f'{key}: la soluzione NON stampa l\'output atteso'))
                checks.append((L.get('start', COMMENT + '\n'), None, ('notout', L['out']), f'{key}: il codice iniziale stampa già l\'output atteso'))
            else:
                checks.append((L['sol'], L['tests'], True, f'{key}: la soluzione NON passa i test'))
                checks.append((L.get('start', COMMENT + '\n'), L['tests'], False, f'{key}: il codice iniziale passa già i test'))
        B = sec['boss']
        for i, p in enumerate(B['phases']):
            checks.append((B['sol'], p['tests'], True, f's{si + 1}/boss fase {i + 1}: la soluzione NON passa'))
        checks.append((B.get('start', COMMENT + '\n'), B['phases'][0]['tests'], False, f's{si + 1}/boss: il codice iniziale passa la fase 1'))
    res = run_many([(c, t) for c, t, _, _ in checks])
    local = res is not None
    outs = {}
    if local:
        for (c, t, want, msg), (ok, out) in zip(checks, res):
            if isinstance(want, tuple):
                same = ok and loose(out) == loose(want[1])
                if same != (want[0] == 'out'):
                    errors.append(msg + (f' [{out.strip()[:200]}]' if want[0] == 'out' else ''))
                continue
            if ok != want:
                errors.append(msg + (f' [{out.strip()[:200]}]' if want and out.strip() else ''))
            if t is None:
                outs[c] = out.rstrip('\n')
    for f in os.listdir(ROOT):
        p = os.path.join(ROOT, f)
        if f != 'world.json':
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    world = json.load(open(os.path.join(ROOT, 'world.json')))
    sections, n = [], 0
    for si, sec in enumerate(course.S):
        folder = f's{si + 1}'
        os.makedirs(os.path.join(ROOT, folder))
        files = []
        for L in sec['levels']:
            n += 1
            key = f"{folder}/{L['id']}"
            typ = L.get('type', 'code')
            if typ == 'predict':
                out = outs.get(L['code'], L.get('out'))
                text = md(L['title'], 'predict', 20, [('Spiegazione', L['expl']), ('Esempio', block(L['ex'])), ('Esercizio', L.get('task', 'Prevedi esattamente cosa stampa il programma, riga per riga.')),
                                                      ('Codice', block(L['code'])), ('Suggerimenti', hints(L['hints'])), ('Soluzione', f'```\n{out}\n```')])
            else:
                start = L.get('start', COMMENT + '\n')
                text = md(L['title'], typ, 25, [('Spiegazione', L['expl']), ('Esempio', block(L['ex'])), ('Esercizio', L['task']), ('Codice', block(start)),
                                               (('Output atteso', f"```\n{L['out']}\n```") if L.get('out') is not None else ('Test', block(L['tests'], TEST_FENCE))), ('Suggerimenti', hints(L['hints'])), ('Soluzione', block(L['sol']))])
            open(os.path.join(ROOT, folder, L['id'] + '.md'), 'w').write(text)
            files.append(f"{folder}/{L['id']}.md")
        B = sec['boss']
        n += 1
        start = B.get('start', COMMENT + '\n')
        parts = [('Spiegazione', B['expl']), ('Esempio', block(B.get('ex', COMMENT))),
                 ('Esercizio', 'Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all\'altra.'),
                 ('Codice', block(start))]
        for i, p in enumerate(B['phases']):
            parts += [(f'Fase {i + 1}', p['task']), (f'Test {i + 1}', block(p['tests'], TEST_FENCE)), (f'Suggerimenti {i + 1}', hints(p['hints']))]
        parts += [('Suggerimenti', hints(B['phases'][0]['hints'])), ('Soluzione', block(B['sol']))]
        open(os.path.join(ROOT, folder, 'boss.md'), 'w').write(md(B['title'], 'boss', 120, parts))
        sections.append({'title': sec['title'], 'description': sec['desc'], 'levels': files, 'boss': f'{folder}/boss.md'})
    world['sections'] = sections
    world.pop('levels', None)
    world.pop('boss', None)
    json.dump(world, open(os.path.join(ROOT, 'world.json'), 'w'), ensure_ascii=False, indent=2)
    print(f'{LANG}: {n} livelli in {len(sections)} sezioni.')
    if errors:
        print('\n'.join('✘ ' + e for e in errors))
        sys.exit(1)
    if local:
        print('✔ verifica locale: tutte le soluzioni passano, nessun codice iniziale passa')


main()
