---
title: "Boss: l'analizzatore di testi"
type: boss
xp: 120
---

# Spiegazione
Il Bibliotecario Oscuro ha nascosto i suoi segreti in testi lunghissimi. Per sconfiggerlo devi analizzarli con le strutture dati di Python: **dizionari, set, comprehension, slicing e ordinamenti**.

# Esempio
```python
testo = "il gatto e il cane"
parole = testo.split()
print(len(set(parole)))   # 4 parole diverse
```

# Esercizio
Costruisci un piccolo analizzatore di testi. Le parole si ottengono con `testo.lower().split()`; considera parole solo le sequenze di lettere (rimuovi la punteggiatura `.,!?;:` con `strip`).

# Codice
```python
def parole(testo):
    pass


def frequenze(testo):
    pass


def top(testo, n):
    pass
```

# Fase 1
Scrivi `parole(testo)`: la lista delle parole in minuscolo, senza la punteggiatura `.,!?;:` attaccata, ignorando quelle che restano vuote.

# Test 1
```python
eq("parole", parole("Ciao, mondo! Ciao."), ["ciao", "mondo", "ciao"])
eq("vuoto", parole(""), [])
eq("solo punteggiatura", parole("... !!!"), [])
```

# Fase 2
Scrivi `frequenze(testo)`: un dizionario `parola → quante volte compare`.

# Test 2
```python
eq("frequenze", frequenze("Il gatto e il cane. Il gatto!"), {"il": 3, "gatto": 2, "e": 1, "cane": 1})
eq("frequenze vuote", frequenze(""), {})
```

# Fase 3
Scrivi `top(testo, n)`: la lista delle `n` parole più frequenti come tuple `(parola, conteggio)`, dalla più frequente; a parità di conteggio, in ordine alfabetico.

# Test 3
```python
t = "b a c b a b d"
eq("top 2", top(t, 2), [("b", 3), ("a", 2)])
eq("top con parità", top("z y x", 2), [("x", 1), ("y", 1)])
eq("n più grande", top("uno", 5), [("uno", 1)])
```

# Suggerimenti
1. In `parole` usa una comprehension: `[p.strip(".,!?;:") for p in testo.lower().split()]` e poi tieni solo quelle non vuote.
2. In `frequenze` riusa `parole(testo)` e un dizionario con `d[p] = d.get(p, 0) + 1`.
3. In `top`: `sorted(frequenze(testo).items(), key=lambda kv: (-kv[1], kv[0]))[:n]`.

# Soluzione
```python
def parole(testo):
    pulite = [p.strip(".,!?;:") for p in testo.lower().split()]
    return [p for p in pulite if p]


def frequenze(testo):
    d = {}
    for p in parole(testo):
        d[p] = d.get(p, 0) + 1
    return d


def top(testo, n):
    return sorted(frequenze(testo).items(), key=lambda kv: (-kv[1], kv[0]))[:n]
```
