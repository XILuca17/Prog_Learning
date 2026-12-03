---
title: "Segnalare un errore: raise"
type: code
xp: 25
---

# Spiegazione
Anche tu puoi **lanciare** un errore quando i dati non vanno bene:

```python
def imposta_eta(eta):
    if eta < 0:
        raise ValueError("età negativa")
    return eta
```

# Esempio
```python
def radice(x):
    if x < 0:
        raise ValueError("negativo")
    return x ** 0.5
```

# Esercizio
Definisci `preleva(saldo, importo)`: restituisce il nuovo saldo; se l'importo supera il saldo lancia `ValueError`.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("prelievo", preleva(100, 30), 70)
try:
    preleva(10, 50)
    check("lancia ValueError", False, "con un importo troppo alto deve lanciare ValueError")
except ValueError:
    check("lancia ValueError", True)
```

# Suggerimenti
1. `if importo > saldo: raise ValueError("...")`
2. Altrimenti `return saldo - importo`.

# Soluzione
```python
def preleva(saldo, importo):
    if importo > saldo:
        raise ValueError("saldo insufficiente")
    return saldo - importo
```
