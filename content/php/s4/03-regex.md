---
title: Espressioni regolari (preg)
type: fill
xp: 30
---

# Spiegazione
PHP usa le regex in stile Perl con le funzioni `preg_*`. Il modello va racchiuso tra delimitatori, di solito `/.../`, seguiti dai flag (`i` = ignora maiuscole, `u` = Unicode):

| Funzione | Uso |
|---|---|
| `preg_match($re, $s, $m)` | 1 se trova, e mette i gruppi in `$m` |
| `preg_match_all($re, $s, $m)` | tutte le occorrenze |
| `preg_replace($re, $sost, $s)` | sostituisce (`$1` = primo gruppo) |
| `preg_split($re, $s)` | divide |

# Esempio
```php
<?php
preg_match('/(\d{2})\/(\d{2})\/(\d{4})/', "nato il 01/12/1999", $m);
echo $m[3];                                               // 1999
echo preg_replace('/\s+/', ' ', "troppi     spazi");      // troppi spazi
```

# Esercizio
Completa le funzioni:

- `estraiPrezzi($testo)` → array dei prezzi come numeri (formato `12,50€` o `3€`)
- `censura($testo)` → sostituisce le parole `bug` e `crash` (senza distinguere maiuscole) con `***`
- `codiceValido($c)` → vero se il codice è del tipo `PX-1234` (PX, trattino, 4 cifre)

# Codice
```php
<?php
function estraiPrezzi(string $testo): array {
    preg_match_all('/(\d+(?:,\d{2})?)€/', $testo, $m);
    return array_map(fn($p) => (float) str_replace(",", ".", $p), $m[___]);
}

function censura(string $testo): string {
    return preg_replace('/\b(bug|crash)\b/___', "***", $testo);
}

function codiceValido(string $c): bool {
    return preg_match('/___PX-\d{4}$/', $c) === ___;
}
```

# Test
```php
eq("prezzi", estraiPrezzi("Spada 12,50€, pozione 3€ e mappa 7,90€"), [12.5, 3.0, 7.9]);
eq("censura", censura("Un Bug e un CRASH, ma niente debug"), "Un *** e un ***, ma niente debug");
eq("codice ok", codiceValido("PX-2026"), true);
eq("codice con extra", codiceValido("XPX-2026"), false);
eq("codice corto", codiceValido("PX-12"), false);
```

# Suggerimenti
1. `$m[0]` contiene le corrispondenze intere, `$m[1]` il primo gruppo (il numero senza il simbolo €).
2. Il flag per ignorare maiuscole e minuscole è `i`.
3. `^` indica l'inizio della stringa; `preg_match` restituisce `1` quando trova.

# Soluzione
```php
<?php
function estraiPrezzi(string $testo): array {
    preg_match_all('/(\d+(?:,\d{2})?)€/', $testo, $m);
    return array_map(fn($p) => (float) str_replace(",", ".", $p), $m[1]);
}

function censura(string $testo): string {
    return preg_replace('/\b(bug|crash)\b/i', "***", $testo);
}

function codiceValido(string $c): bool {
    return preg_match('/^PX-\d{4}$/', $c) === 1;
}
```
