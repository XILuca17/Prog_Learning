---
title: Funzioni magiche
type: code
topic: funzioni
xp: 30
---

# Spiegazione
Una **funzione** è un pezzo di codice con un nome, che puoi riutilizzare. Si crea con `def`, riceve dei **parametri** e con `return` restituisce un risultato.

```python
def doppio(x):
    return x * 2

print(doppio(21))   # 42
```

I parametri possono avere un **valore predefinito**: `def saluta(nome="amico")`.

`return` termina subito la funzione. Una funzione senza `return` restituisce `None`.

# Esempio
```python
def area_rettangolo(base, altezza=1):
    return base * altezza

print(area_rettangolo(3, 4))  # 12
print(area_rettangolo(5))     # 5
```

# Esercizio
Scrivi due funzioni:

1. `celsius_a_fahrenheit(c)` che converte una temperatura: **F = C × 9 / 5 + 32**
2. `stato_acqua(c)` che restituisce `"ghiaccio"` se c ≤ 0, `"vapore"` se c ≥ 100, altrimenti `"liquida"`.

# Codice
```python
def celsius_a_fahrenheit(c):
    # scrivi qui
    pass


def stato_acqua(c):
    # scrivi qui
    pass
```

# Test
```python
eq("0 °C = 32 °F", celsius_a_fahrenheit(0), 32)
eq("100 °C = 212 °F", celsius_a_fahrenheit(100), 212)
eq("-40 °C = -40 °F", celsius_a_fahrenheit(-40), -40)
eq("37 °C", round(celsius_a_fahrenheit(37), 1), 98.6)
eq("-5 → ghiaccio", stato_acqua(-5), "ghiaccio")
eq("0 → ghiaccio", stato_acqua(0), "ghiaccio")
eq("25 → liquida", stato_acqua(25), "liquida")
eq("100 → vapore", stato_acqua(100), "vapore")
```

# Suggerimenti
1. Sostituisci `pass` con `return` seguito dal calcolo: `return c * 9 / 5 + 32`.
2. In `stato_acqua` usa `if`, `elif` ed `else`, con un `return` in ogni ramo.
3. Ricorda: "≤" in Python si scrive `<=`, "≥" si scrive `>=`.

# Soluzione
```python
def celsius_a_fahrenheit(c):
    return c * 9 / 5 + 32


def stato_acqua(c):
    if c <= 0:
        return "ghiaccio"
    elif c >= 100:
        return "vapore"
    else:
        return "liquida"
```
