---
title: Espressioni regolari
type: fill
xp: 35
---

# Spiegazione
Le **espressioni regolari** (regex) descrivono modelli di testo. Il modulo è `re`:

| Simbolo | Significato |
|---|---|
| `\d` | una cifra |
| `\w` | lettera, cifra o `_` |
| `\s` | spazio |
| `.` | un carattere qualsiasi |
| `+` `*` `?` | uno o più, zero o più, facoltativo |
| `{2,4}` | da 2 a 4 volte |
| `[a-z]` | un carattere dell'intervallo |
| `^` `$` | inizio e fine |
| `( )` | gruppo da catturare |

Funzioni: `re.findall`, `re.search`, `re.fullmatch`, `re.sub`. Scrivi i modelli come stringhe **raw**: `r"\d+"`.

# Esempio
```python
import re
print(re.findall(r"\d+", "3 draghi e 12 slime"))       # ['3', '12']
print(re.sub(r"\s+", " ", "troppi    spazi"))           # troppi spazi
m = re.search(r"(\w+)@(\w+)\.it", "scrivi a ada@pixel.it")
print(m.group(1), m.group(2))                           # ada pixel
```

# Esercizio
Completa le funzioni:

- `numeri(testo)` → la lista degli interi presenti nel testo
- `targa_valida(t)` → `True` se `t` è una targa italiana del tipo `AB123CD` (2 lettere maiuscole, 3 cifre, 2 lettere maiuscole)
- `nascondi_email(testo)` → sostituisce ogni email con `[email]`

# Codice
```python
import re

def numeri(testo):
    return [int(n) for n in re.___(r"\d+", testo)]

def targa_valida(t):
    return re.___(r"[A-Z]{2}\d{___}[A-Z]{2}", t) is not None

def nascondi_email(testo):
    return re.___(r"[\w.]+@[\w.]+\.\w+", "[email]", testo)
```

# Test
```python
eq("numeri", numeri("ho 3 gatti, 12 pesci e 0 cani"), [3, 12, 0])
eq("targa ok", targa_valida("AB123CD"), True)
eq("targa troppo lunga", targa_valida("AB1234CD"), False)
eq("targa minuscola", targa_valida("ab123cd"), False)
eq("targa con extra", targa_valida("XAB123CD"), False)
eq("email", nascondi_email("scrivi a ada@pixel.it o bob.r@x.com"), "scrivi a [email] o [email]")
```

# Suggerimenti
1. Per trovare **tutte** le occorrenze: `findall`.
2. Per controllare che **tutta** la stringa rispetti il modello: `fullmatch`. Le cifre della targa sono esattamente `3`.
3. Per sostituire: `sub`.

# Soluzione
```python
import re

def numeri(testo):
    return [int(n) for n in re.findall(r"\d+", testo)]

def targa_valida(t):
    return re.fullmatch(r"[A-Z]{2}\d{3}[A-Z]{2}", t) is not None

def nascondi_email(testo):
    return re.sub(r"[\w.]+@[\w.]+\.\w+", "[email]", testo)
```
