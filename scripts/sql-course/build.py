#!/usr/bin/env python3
# Genera il mondo SQL (content/sql) da course.py e verifica ogni livello con SQLite:
#  - la soluzione supera i test (ogni fase per i boss)
#  - il codice iniziale (o la query sbagliata) NON li supera
#  - le soluzioni dei "prevedi la tabella" sono calcolate eseguendo la query
# Uso: python3 scripts/sql-course/build.py
import json, os, shutil, sqlite3, sys

sys.path.insert(0, os.path.dirname(__file__))
from course import S, BOSS_SOLUTIONS  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'content', 'sql'))


def select_tests(sol, cols, ordered, src):
    s = sol.strip().rstrip(';')
    colstr = ', '.join(cols)
    t = [
        (f'le colonne sono: {colstr}', f"SELECT group_concat(name, ', ') = '{colstr}' FROM (SELECT name FROM pragma_table_info('{src}') ORDER BY cid);"),
        ('il numero di righe è giusto', f'SELECT (SELECT COUNT(*) FROM {src}) = (SELECT COUNT(*) FROM ({s}));'),
        ('le righe sono quelle giuste', f'SELECT NOT EXISTS (SELECT * FROM {src} EXCEPT SELECT * FROM ({s})) AND NOT EXISTS (SELECT * FROM ({s}) EXCEPT SELECT * FROM {src});'),
    ]
    if ordered:
        key = " || '|' || ".join(f'quote({c})' for c in cols)
        t.append(("le righe sono nell'ordine giusto",
                  f"SELECT (SELECT group_concat(k, ';') FROM (SELECT {key} AS k FROM {src})) = (SELECT group_concat(k, ';') FROM (SELECT {key} AS k FROM ({s})));"))
    return t


def split_sql(code):
    out, cur = [], ''
    for line in code.split('\n'):
        cur += line + '\n'
        if sqlite3.complete_statement(cur):
            out.append(cur.strip())
            cur = ''
    if cur.strip() and not all(l.strip().startswith('--') for l in cur.strip().split('\n')):
        out.append(cur.strip())
    return out


def run(setup, code, tests):
    """Emula il worker: esegue il codice, crea `risultato` dall'ultima SELECT, poi i test. True se passano tutti."""
    db = sqlite3.connect(':memory:')
    try:
        if setup:
            db.executescript(setup)
        last = None
        for st in split_sql(code):
            cur = db.execute(st)
            if cur.description:
                cur.fetchall()
                last = st
        if last:
            try:
                db.execute('CREATE TEMP TABLE risultato AS ' + last.rstrip(';'))
            except sqlite3.Error:
                pass
        for name, q in tests:
            try:
                v = db.execute(q).fetchone()
                if not v or v[0] != 1:
                    return False, name
            except sqlite3.Error as e:
                return False, f'{name}: {e}'
        return True, ''
    except sqlite3.Error as e:
        return False, f'errore: {e}'
    finally:
        db.close()


def fmt(v):
    if v is None:
        return 'NULL'
    if isinstance(v, float):
        return str(int(v)) if v.is_integer() else repr(v)
    return str(v)


def table_output(setup, code):
    """La stessa tabella ASCII che stampa il runtime SQL del gioco."""
    db = sqlite3.connect(':memory:')
    if setup:
        db.executescript(setup)
    res = None
    for st in split_sql(code):
        cur = db.execute(st)
        if cur.description:
            res = ([d[0] for d in cur.description], cur.fetchall())
    cols, rows = res
    cells = [cols] + [[fmt(v) for v in r] for r in rows]
    w = [max(len(r[i]) for r in cells) for i in range(len(cols))]
    line = lambda r: '| ' + ' | '.join(c.ljust(w[i]) for i, c in enumerate(r)) + ' |'
    sep = '+-' + '-+-'.join('-' * n for n in w) + '-+'
    return '\n'.join([sep, line(cols), sep] + [line(r) for r in cells[1:]] + [sep, f"({len(rows)} {'riga' if len(rows) == 1 else 'righe'})"])


def tests_block(tests):
    return '```sql\n' + '\n'.join(f'-- {n}\n{q}' for n, q in tests) + '\n```'


def md(title, typ, xp, parts):
    out = [f'---\ntitle: "{title}"\ntype: {typ}\nxp: {xp}\n---\n']
    for head, body in parts:
        if body is None:
            continue
        out.append(f'# {head}\n{body.strip()}\n')
    return '\n'.join(out)


def sqlblock(code):
    return f'```sql\n{code.strip()}\n```'


def hints(h):
    return '\n'.join(f'{i + 1}. {x}' for i, x in enumerate(h))


def build():
    errors = []
    if os.path.isdir(ROOT):
        for f in os.listdir(ROOT):
            p = os.path.join(ROOT, f)
            if f != 'world.json':
                shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    world = json.load(open(os.path.join(ROOT, 'world.json')))
    sections = []
    n = 0
    for sec in S:
        folder = sec['folder']
        os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
        files = []
        for L in sec['levels']:
            n += 1
            key = f"{folder}/{L['id']}"
            data = L.get('data') or ''
            typ = L['type']
            if typ == 'predict':
                out = table_output(data, L['code'])
                text = md(L['title'], 'predict', 20, [
                    ('Spiegazione', L['expl']), ('Esempio', sqlblock(L['ex'])), ('Esercizio', L['task']),
                    ('Dati', sqlblock(data) if data else None), ('Codice', sqlblock(L['code'])),
                    ('Suggerimenti', hints(L['hints'])), ('Soluzione', f'```\n{out}\n```')])
            else:
                tests = L.get('tests') or select_tests(L['sol'], L['cols'], L['ordered'], 'risultato')
                start = L.get('start', '-- scrivi qui\n')
                ok, why = run(data, L['sol'], tests)
                if not ok:
                    errors.append(f'{key}: la soluzione non passa ({why})')
                ok2, _ = run(data, start, tests)
                if ok2:
                    errors.append(f'{key}: il codice iniziale passa già i test')
                text = md(L['title'], typ, 25, [
                    ('Spiegazione', L['expl']), ('Esempio', sqlblock(L['ex'])), ('Esercizio', L['task']),
                    ('Dati', sqlblock(data) if data else None), ('Codice', sqlblock(start) if typ != 'code' else '```sql\n-- scrivi qui la tua query\n\n```'),
                    ('Test', tests_block(tests)), ('Suggerimenti', hints(L['hints'])), ('Soluzione', sqlblock(L['sol']))])
            open(os.path.join(ROOT, folder, L['id'] + '.md'), 'w').write(text)
            files.append(f"{folder}/{L['id']}.md")
        # boss
        B = sec['boss']
        data = B.get('data') or ''
        phases = B['phases']
        uses_views = all('view' in p for p in phases)
        if uses_views:
            sol = '\n\n'.join(f"CREATE VIEW {p['view']} AS\n{p['sol']};" for p in phases)
            ptests = [select_tests(p['sol'], p['cols'], p['ordered'], p['view']) for p in phases]
            start = '-- crea qui le tue viste\n'
        else:
            sol = BOSS_SOLUTIONS[folder]
            ptests = [p['tests'] for p in phases]
            start = '-- scrivi qui le istruzioni, una fase dopo l\'altra\n'
        for i, t in enumerate(ptests):
            ok, why = run(data, sol, t)
            if not ok:
                errors.append(f'{folder}/boss fase {i + 1}: la soluzione non passa ({why})')
        if run(data, start, ptests[0])[0]:
            errors.append(f'{folder}/boss: il codice iniziale passa la fase 1')
        parts = [('Spiegazione', B['expl']), ('Esempio', sqlblock('CREATE VIEW esempio AS\nSELECT nome FROM eroi;' if uses_views else '-- un\'istruzione per riga, terminata da ;')),
                 ('Esercizio', 'Il boss ha **3 vite**: ogni fase superata gliene toglie una. Leggi l\'obiettivo della fase attuale nella lista qui sotto.'),
                 ('Dati', sqlblock(data) if data else None), ('Codice', sqlblock(start))]
        for i, p in enumerate(phases):
            parts.append((f'Fase {i + 1}', p['task']))
            parts.append((f'Test {i + 1}', tests_block(ptests[i])))
            parts.append((f'Suggerimenti {i + 1}', hints(p['hints'])))
        parts.append(('Suggerimenti', hints(phases[0]['hints'])))
        parts.append(('Soluzione', sqlblock(sol)))
        open(os.path.join(ROOT, folder, 'boss.md'), 'w').write(md(B['title'], 'boss', 120, parts))
        sections.append({'title': sec['title'], 'description': sec['desc'], 'levels': files, 'boss': f'{folder}/boss.md'})
        n += 1
    world['sections'] = sections
    world.pop('levels', None)
    world.pop('boss', None)
    json.dump(world, open(os.path.join(ROOT, 'world.json'), 'w'), ensure_ascii=False, indent=2)
    print(f'{n} livelli scritti in {len(sections)} sezioni.')
    if errors:
        print('\n'.join('✘ ' + e for e in errors))
        sys.exit(1)
    print('✔ tutte le soluzioni passano e tutti i codici iniziali falliscono (verifica SQLite)')


if __name__ == '__main__':
    build()
