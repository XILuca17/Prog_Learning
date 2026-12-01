---
title: Classi e oggetti
type: code
xp: 30
---

# Spiegazione
Una **classe** è uno stampo per creare **oggetti** che hanno dati (attributi) e azioni (metodi).

```python
class Cane:
    specie = "canis"            # attributo di classe (condiviso)

    def __init__(self, nome):   # costruttore
        self.nome = nome        # attributo dell'istanza

    def abbaia(self):           # metodo
        return f"{self.nome}: Bau!"

fido = Cane("Fido")
fido.abbaia()
```

- `__init__` viene chiamato quando crei l'oggetto con `Cane(...)`
- `self` è l'oggetto stesso: ogni metodo lo riceve come primo parametro
- gli attributi di classe sono condivisi da tutte le istanze

# Esempio
```python
class Contatore:
    def __init__(self):
        self.valore = 0
    def incrementa(self, passo=1):
        self.valore += passo
        return self

c = Contatore().incrementa().incrementa(5)
print(c.valore)   # 6
```

# Esercizio
Scrivi la classe `Personaggio`:

- `Personaggio(nome, vita=100)` salva nome e vita
- `colpito(danno)` toglie vita, senza scendere sotto 0, e restituisce la vita rimasta
- `cura(punti)` aggiunge vita, senza superare la vita iniziale
- `vivo()` restituisce `True` se la vita è maggiore di 0

# Codice
```python
class Personaggio:
    pass
```

# Test
```python
p = Personaggio("Ada")
eq("nome", p.nome, "Ada")
eq("vita iniziale", p.vita, 100)
eq("colpito", p.colpito(30), 70)
eq("cura oltre il massimo", (p.cura(50), p.vita)[1], 100)
eq("ko", p.colpito(500), 0)
eq("non vivo", p.vivo(), False)
q = Personaggio("Bob", vita=20)
eq("vita personalizzata", q.vita, 20)
eq("vivo", q.vivo(), True)
```

# Suggerimenti
1. In `__init__` salva anche la vita massima, ad esempio in `self.vita_max`.
2. Per i limiti usa `max(0, ...)` e `min(self.vita_max, ...)`.
3. Ricorda `self` come primo parametro di ogni metodo.

# Soluzione
```python
class Personaggio:
    def __init__(self, nome, vita=100):
        self.nome = nome
        self.vita = vita
        self.vita_max = vita

    def colpito(self, danno):
        self.vita = max(0, self.vita - danno)
        return self.vita

    def cura(self, punti):
        self.vita = min(self.vita_max, self.vita + punti)

    def vivo(self):
        return self.vita > 0
```
