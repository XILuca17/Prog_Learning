---
title: "Boss: il lettore di log maledetti"
type: boss
xp: 160
---

# Spiegazione
Il server del castello produce log infiniti e pieni di righe rovinate. Per sconfiggere il Demone dei Log devi leggerli **senza esplodere**: generatori per non riempire la memoria, eccezioni per le righe rotte e un context manager per misurare il lavoro.

# Esempio
```python
righe = ["INFO avvio", "ERROR disco pieno"]
errori = (r for r in righe if r.startswith("ERROR"))
print(next(errori))   # ERROR disco pieno
```

# Esercizio
Ogni riga valida ha il formato `LIVELLO|secondi|messaggio`, ad esempio `ERROR|12|disco pieno`. Le righe che non rispettano il formato vanno segnalate o saltate.

# Codice
```python
class RigaRotta(Exception):
    pass


def analizza(riga):
    pass


def righe_valide(righe):
    pass


class Contatore:
    pass
```

# Fase 1
Scrivi `analizza(riga)`: restituisce la tupla `(livello, secondi, messaggio)` con i secondi come intero. Se la riga non ha esattamente 3 parti o i secondi non sono un intero, solleva `RigaRotta`.

# Test 1
```python
eq("riga valida", analizza("ERROR|12|disco pieno"), ("ERROR", 12, "disco pieno"))
for rotta in ["ciao", "INFO|x|testo", "A|1|b|c"]:
    try:
        analizza(rotta)
        check(f"rotta: {rotta}", False, "doveva sollevare RigaRotta")
    except RigaRotta:
        check(f"rotta: {rotta}", True)
```

# Fase 2
Scrivi il **generatore** `righe_valide(righe)`: produce le tuple delle righe valide, saltando quelle rotte. Deve funzionare anche con sorgenti infinite (usa `yield`, non costruire liste).

# Test 2
```python
import itertools
log = ["INFO|1|avvio", "spazzatura", "ERROR|5|disco pieno", "WARN|x|?"]
eq("valide", list(righe_valide(log)), [("INFO", 1, "avvio"), ("ERROR", 5, "disco pieno")])
infinito = itertools.cycle(["INFO|1|ping", "rotta"])
eq("sorgente infinita", list(itertools.islice(righe_valide(infinito), 3)), [("INFO", 1, "ping")] * 3)
```

# Fase 3
Scrivi la classe `Contatore`, un context manager: dentro il `with` si chiama `c.conta(tupla)` per ogni riga e alla fine del blocco (anche in caso di errore) `c.riassunto` diventa un dizionario `livello → quante righe`.

# Test 3
```python
with Contatore() as c:
    for t in [("INFO", 1, "a"), ("ERROR", 2, "b"), ("INFO", 3, "c")]:
        c.conta(t)
eq("riassunto", c.riassunto, {"INFO": 2, "ERROR": 1})
try:
    with Contatore() as c2:
        c2.conta(("WARN", 1, "x"))
        raise RuntimeError("crash")
except RuntimeError:
    pass
eq("riassunto anche dopo un crash", c2.riassunto, {"WARN": 1})
```

# Suggerimenti
1. In `analizza` usa `riga.split("|")`, controlla la lunghezza e converti con `int()` dentro un `try` che trasforma il `ValueError` in `RigaRotta`.
2. `righe_valide` è un ciclo `for` con `try: yield analizza(r)` ed `except RigaRotta: continue`.
3. `Contatore.__enter__` prepara un dizionario e restituisce `self`; `__exit__(self, tipo, valore, tb)` copia i conteggi in `self.riassunto` e restituisce `False` (così l'eccezione non viene nascosta).

# Soluzione
```python
class RigaRotta(Exception):
    pass


def analizza(riga):
    parti = riga.split("|")
    if len(parti) != 3:
        raise RigaRotta(riga)
    livello, secondi, messaggio = parti
    try:
        return (livello, int(secondi), messaggio)
    except ValueError as e:
        raise RigaRotta(riga) from e


def righe_valide(righe):
    for r in righe:
        try:
            yield analizza(r)
        except RigaRotta:
            continue


class Contatore:
    def __enter__(self):
        self._conteggi = {}
        self.riassunto = {}
        return self

    def conta(self, tupla):
        livello = tupla[0]
        self._conteggi[livello] = self._conteggi.get(livello, 0) + 1

    def __exit__(self, tipo, valore, traccia):
        self.riassunto = dict(self._conteggi)
        return False
```
