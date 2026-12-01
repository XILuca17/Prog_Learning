---
title: JSON e type hint
type: order
xp: 35
---

# Spiegazione
**JSON** è il formato più usato per scambiare dati. Il modulo `json` converte tra testo JSON e oggetti Python:

```python
import json
testo = json.dumps({"nome": "Ada", "linguaggi": ["Python"]})   # da Python a testo
dati = json.loads(testo)                                         # da testo a Python
```

I **type hint** documentano i tipi attesi. Python non li controlla mentre gira, ma strumenti come *mypy* e gli editor sì:

```python
from typing import Optional

def cerca(utenti: list[dict], nome: str) -> Optional[dict]:
    ...
```

Tipi utili: `list[int]`, `dict[str, float]`, `tuple[int, int]`, `Optional[str]` (= `str | None`), `Callable`.

# Esempio
```python
import json
print(json.dumps({"b": 1, "a": [True, None]}, sort_keys=True))
# {"a": [true, null], "b": 1}
```

# Esercizio
Riordina le righe della funzione tipizzata `aggiungi_punti(json_testo, nome, punti)`: legge un JSON con la classifica (`nome → punti`), aggiunge i punti al giocatore (che può essere nuovo) e restituisce il nuovo JSON con le chiavi ordinate.

# Codice
```python
import json

def aggiungi_punti(json_testo: str, nome: str, punti: int) -> str:
    classifica: dict[str, int] = json.loads(json_testo)
    classifica[nome] = classifica.get(nome, 0) + punti
    return json.dumps(classifica, sort_keys=True)
```

# Test
```python
eq("giocatore esistente", aggiungi_punti('{"Ada": 5}', "Ada", 3), '{"Ada": 8}')
eq("giocatore nuovo", aggiungi_punti('{"Zed": 1}', "Ada", 2), '{"Ada": 2, "Zed": 1}')
```

# Suggerimenti
1. L'import va per primo, poi la firma della funzione.
2. Prima si legge il JSON (`loads`), poi si aggiornano i punti, infine si riscrive (`dumps`).

# Soluzione
```python
import json

def aggiungi_punti(json_testo: str, nome: str, punti: int) -> str:
    classifica: dict[str, int] = json.loads(json_testo)
    classifica[nome] = classifica.get(nome, 0) + punti
    return json.dumps(classifica, sort_keys=True)
```
