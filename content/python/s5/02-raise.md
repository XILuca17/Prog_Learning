---
title: Eccezioni personalizzate
type: code
xp: 30
---

# Spiegazione
Puoi creare le **tue** eccezioni ereditando da `Exception`, così chi usa il tuo codice può intercettare proprio quell'errore:

```python
class SaldoInsufficiente(Exception):
    pass

def preleva(saldo, importo):
    if importo > saldo:
        raise SaldoInsufficiente(f"mancano {importo - saldo} €")
    return saldo - importo
```

Le eccezioni formano una **gerarchia**: `except Exception` intercetta anche le sottoclassi. È buona pratica creare una classe base per tutti gli errori della tua libreria.

`raise ... from e` collega un nuovo errore a quello originale.

# Esempio
```python
try:
    preleva(10, 50)
except SaldoInsufficiente as e:
    print("Operazione rifiutata:", e)
```

# Esercizio
Scrivi un validatore di password:

- la classe `PasswordNonValida(Exception)`
- le sottoclassi `TroppoCorta` e `SenzaNumeri`
- la funzione `valida(password)` che solleva `TroppoCorta` se ha meno di 8 caratteri, `SenzaNumeri` se non contiene cifre, altrimenti restituisce `True`

# Codice
```python
class PasswordNonValida(Exception):
    pass


def valida(password):
    pass
```

# Test
```python
eq("valida", valida("draghi2026"), True)
try:
    valida("abc1")
    check("troppo corta", False, "doveva sollevare TroppoCorta")
except TroppoCorta:
    check("troppo corta", True)
try:
    valida("solamentelettere")
    check("senza numeri", False, "doveva sollevare SenzaNumeri")
except SenzaNumeri:
    check("senza numeri", True)
check("gerarchia", issubclass(TroppoCorta, PasswordNonValida) and issubclass(SenzaNumeri, PasswordNonValida))
```

# Suggerimenti
1. Le sottoclassi si scrivono `class TroppoCorta(PasswordNonValida): pass`.
2. Per controllare se c'è almeno una cifra: `any(c.isdigit() for c in password)`.
3. Per sollevare un errore: `raise TroppoCorta("almeno 8 caratteri")`.

# Soluzione
```python
class PasswordNonValida(Exception):
    pass


class TroppoCorta(PasswordNonValida):
    pass


class SenzaNumeri(PasswordNonValida):
    pass


def valida(password):
    if len(password) < 8:
        raise TroppoCorta("almeno 8 caratteri")
    if not any(c.isdigit() for c in password):
        raise SenzaNumeri("serve almeno una cifra")
    return True
```
