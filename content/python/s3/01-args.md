---
title: "*args e **kwargs"
type: code
xp: 30
---

# Spiegazione
Una funzione può accettare un numero **variabile** di argomenti:

- `*args` raccoglie gli argomenti posizionali in più in una **tupla**
- `**kwargs` raccoglie gli argomenti con nome in più in un **dizionario**

```python
def somma(*numeri):
    return sum(numeri)

somma(1, 2, 3)          # 6

def scheda(nome, **dati):
    return nome, dati

scheda("Ada", eta=36)   # ('Ada', {'eta': 36})
```

Si possono anche "spacchettare" quando si chiama: `somma(*[1, 2])`, `f(**{"x": 1})`.

Ordine dei parametri: normali, `*args`, parametri solo-nome, `**kwargs`.

# Esempio
```python
def saluta(*nomi, saluto="Ciao"):
    return [f"{saluto} {n}" for n in nomi]

print(saluta("Ada", "Bob", saluto="Hey"))
```

# Esercizio
Scrivi:

1. `media(*numeri)` → la media dei numeri passati (0 se non ne passi nessuno)
2. `tag(nome, contenuto, **attributi)` → una stringa HTML con gli attributi in ordine alfabetico, ad esempio `tag("a", "Home", href="/", id="x")` → `'<a href="/" id="x">Home</a>'`

# Codice
```python
def media(*numeri):
    pass


def tag(nome, contenuto, **attributi):
    pass
```

# Test
```python
eq("media di 3", media(2, 4, 6), 4)
eq("media di uno", media(5), 5)
eq("media vuota", media(), 0)
eq("media da lista spacchettata", media(*[1, 2]), 1.5)
eq("tag senza attributi", tag("p", "ciao"), "<p>ciao</p>")
eq("tag con attributi", tag("a", "Home", id="x", href="/"), '<a href="/" id="x">Home</a>')
```

# Suggerimenti
1. In `media`, `numeri` è una tupla: `sum(numeri) / len(numeri)`, ma attenzione alla tupla vuota.
2. In `tag` scorri `sorted(attributi.items())` e costruisci pezzi come `f' {k}="{v}"'`.
3. Unisci i pezzi con `"".join(...)`.

# Soluzione
```python
def media(*numeri):
    if not numeri:
        return 0
    return sum(numeri) / len(numeri)


def tag(nome, contenuto, **attributi):
    attr = "".join(f' {k}="{v}"' for k, v in sorted(attributi.items()))
    return f"<{nome}{attr}>{contenuto}</{nome}>"
```
