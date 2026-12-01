---
title: Context manager e with
type: order
xp: 35
---

# Spiegazione
Il blocco `with` garantisce che una risorsa venga **rilasciata** anche in caso di errore:

```python
with open("dati.txt") as f:      # il file viene chiuso in ogni caso
    testo = f.read()
```

Un **context manager** è un oggetto con `__enter__` (eseguito all'inizio) e `__exit__` (eseguito alla fine, anche dopo un'eccezione). Il modo più semplice per crearne uno è `contextlib.contextmanager` con un generatore:

```python
from contextlib import contextmanager

@contextmanager
def titolo(nome):
    print(f"--- {nome} ---")
    yield                    # qui viene eseguito il corpo del with
    print("-" * 9)
```

Il codice dopo `yield` va messo in un `finally` se deve girare anche in caso di errore.

# Esempio
```python
import io
with io.StringIO() as buffer:
    buffer.write("ciao")
    print(buffer.getvalue())
```

# Esercizio
Riordina le righe del context manager `registro(log, nome)`: aggiunge alla lista `log` la riga `"inizio nome"`, poi esegue il blocco e **in ogni caso** aggiunge `"fine nome"`.

# Codice
```python
from contextlib import contextmanager

@contextmanager
def registro(log, nome):
    log.append(f"inizio {nome}")
    try:
        yield
    finally:
        log.append(f"fine {nome}")
```

# Test
```python
log = []
with registro(log, "A"):
    log.append("lavoro")
eq("ordine", log, ["inizio A", "lavoro", "fine A"])
log2 = []
try:
    with registro(log2, "B"):
        raise ValueError("ops")
except ValueError:
    pass
eq("fine anche con errore", log2, ["inizio B", "fine B"])
```

# Suggerimenti
1. Import e decoratore stanno sopra la funzione.
2. Prima si registra l'inizio, poi il `try` con lo `yield`.
3. Il `finally` contiene la riga di fine e ha lo stesso rientro del `try`.

# Soluzione
```python
from contextlib import contextmanager

@contextmanager
def registro(log, nome):
    log.append(f"inizio {nome}")
    try:
        yield
    finally:
        log.append(f"fine {nome}")
```
