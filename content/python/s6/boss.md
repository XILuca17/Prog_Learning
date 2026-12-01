---
title: "Boss finale: l'interprete di comandi"
type: boss
xp: 200
---

# Spiegazione
Ultimo boss del mondo Python: il **Grande Interprete**. Per batterlo costruirai un mini linguaggio di comandi per un magazzino, usando tutto Python: **classi, eccezioni, `match`, regex, `collections` e JSON**.

# Esempio
```python
match "aggiungi 3 mele".split():
    case ["aggiungi", n, oggetto]:
        print(int(n), oggetto)
```

# Esercizio
La classe `Magazzino` esegue comandi testuali:

- `aggiungi N oggetto` → aggiunge N pezzi
- `togli N oggetto` → toglie N pezzi (errore se non bastano)
- `conta oggetto` → restituisce la quantità
- `esporta` → restituisce lo stato in JSON con le chiavi ordinate (senza gli oggetti a quota 0)

Tutti gli errori sono `ComandoNonValido`.

# Codice
```python
import json
import re
from collections import Counter


class ComandoNonValido(Exception):
    pass


class Magazzino:
    def __init__(self):
        self.scorte = Counter()

    def esegui(self, comando):
        pass
```

# Fase 1
Fai funzionare `aggiungi` e `conta` (gli oggetti mai visti valgono 0). `esegui("aggiungi 3 mele")` restituisce la nuova quantità di quell'oggetto. `N` deve essere un intero positivo scritto con sole cifre.

# Test 1
```python
m = Magazzino()
eq("aggiungi", m.esegui("aggiungi 3 mele"), 3)
eq("aggiungi ancora", m.esegui("aggiungi 2 mele"), 5)
eq("conta", m.esegui("conta mele"), 5)
eq("conta sconosciuto", m.esegui("conta pere"), 0)
```

# Fase 2
Aggiungi `togli`. Se i pezzi non bastano, o il comando è sconosciuto o scritto male (es. `aggiungi tre mele`, `vola`), solleva `ComandoNonValido`.

# Test 2
```python
m2 = Magazzino()
m2.esegui("aggiungi 4 spade")
eq("togli", m2.esegui("togli 1 spade"), 3)
for sbagliato in ["togli 9 spade", "aggiungi tre mele", "vola", "togli 1 draghi", "aggiungi -2 x"]:
    try:
        m2.esegui(sbagliato)
        check(f"rifiuta: {sbagliato}", False, "doveva sollevare ComandoNonValido")
    except ComandoNonValido:
        check(f"rifiuta: {sbagliato}", True)
eq("spade intatte", m2.esegui("conta spade"), 3)
```

# Fase 3
Aggiungi `esporta`: il JSON ordinato delle scorte maggiori di zero. Ignora gli spazi in più nei comandi e le maiuscole (`"  AGGIUNGI  2   Pane "` è valido e l'oggetto si chiama `pane`).

# Test 3
```python
m3 = Magazzino()
m3.esegui("  AGGIUNGI  2   Pane ")
m3.esegui("aggiungi 1 arco")
m3.esegui("aggiungi 1 elmo")
m3.esegui("togli 1 elmo")
eq("esporta", m3.esegui("esporta"), '{"arco": 1, "pane": 2}')
```

# Suggerimenti
1. Normalizza il comando con `comando.lower().split()` (gestisce gli spazi in più) e poi usa `match` su una lista: `case ["aggiungi", n, oggetto]:`.
2. Per controllare `N` usa `re.fullmatch(r"\d+", n)` e che sia maggiore di zero; altrimenti `raise ComandoNonValido(...)`.
3. Per esportare: `json.dumps({k: v for k, v in self.scorte.items() if v > 0}, sort_keys=True)`.

# Soluzione
```python
import json
import re
from collections import Counter


class ComandoNonValido(Exception):
    pass


class Magazzino:
    def __init__(self):
        self.scorte = Counter()

    @staticmethod
    def _numero(n):
        if not re.fullmatch(r"\d+", n) or int(n) == 0:
            raise ComandoNonValido(f"quantità non valida: {n}")
        return int(n)

    def esegui(self, comando):
        match comando.lower().split():
            case ["aggiungi", n, oggetto]:
                self.scorte[oggetto] += self._numero(n)
                return self.scorte[oggetto]
            case ["togli", n, oggetto]:
                q = self._numero(n)
                if self.scorte[oggetto] < q:
                    raise ComandoNonValido(f"non ci sono abbastanza {oggetto}")
                self.scorte[oggetto] -= q
                return self.scorte[oggetto]
            case ["conta", oggetto]:
                return self.scorte[oggetto]
            case ["esporta"]:
                return json.dumps({k: v for k, v in self.scorte.items() if v > 0}, sort_keys=True)
            case _:
                raise ComandoNonValido(comando)
```
