---
title: try, except, finally
type: predict
xp: 30
---

# Spiegazione
Quando qualcosa va storto Python solleva un'**eccezione**. Puoi intercettarla invece di far crashare il programma:

```python
try:
    n = int(testo)
except ValueError:
    print("Non è un numero!")
else:
    print("Tutto ok")          # solo se NON ci sono stati errori
finally:
    print("Questo sempre")     # in ogni caso, anche dopo return
```

- puoi intercettare più tipi: `except (KeyError, IndexError):`
- `except ZeroDivisionError as e:` dà accesso al messaggio con `str(e)`
- con `raise` sollevi un'eccezione tu stesso

Intercetta solo gli errori che sai gestire: un `except:` "vuoto" nasconde anche i bug!

# Esempio
```python
def dividi(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```python
def prova(valore):
    try:
        numero = int(valore)
        risultato = 10 // numero
    except ValueError:
        return "non è un numero"
    except ZeroDivisionError as e:
        return f"errore: {type(e).__name__}"
    else:
        return f"ok {risultato}"
    finally:
        print(f"provato {valore!r}")

print(prova("5"))
print(prova("zero"))
print(prova("0"))
```

# Suggerimenti
1. Il blocco `finally` viene eseguito **prima** che la funzione restituisca il valore, quindi la sua riga viene stampata prima del risultato.
2. `int("zero")` solleva `ValueError`; `10 // 0` solleva `ZeroDivisionError`.
3. `{valore!r}` stampa la rappresentazione della stringa, con gli apici.

# Soluzione
```
provato '5'
ok 2
provato 'zero'
non è un numero
provato '0'
errore: ZeroDivisionError
```
