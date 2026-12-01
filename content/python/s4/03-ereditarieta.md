---
title: Ereditarietà
type: predict
xp: 30
---

# Spiegazione
Una classe può **ereditare** da un'altra: prende tutti i suoi attributi e metodi e può aggiungerne o **ridefinirne** alcuni.

```python
class Animale:
    def __init__(self, nome):
        self.nome = nome
    def verso(self):
        return "..."

class Gatto(Animale):          # Gatto eredita da Animale
    def verso(self):           # ridefinizione (override)
        return "Miao"
```

- `super()` permette di chiamare il metodo della classe genitore
- `isinstance(obj, Classe)` controlla anche le classi genitori
- tutte le classi ereditano da `object`

Chiamare lo stesso metodo su oggetti di classi diverse, ognuna con il suo comportamento, si chiama **polimorfismo**.

# Esempio
```python
class Cucciolo(Gatto):
    def verso(self):
        return super().verso() + " (piano)"

print(Cucciolo("Pixel").verso())   # Miao (piano)
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```python
class Nemico:
    def __init__(self, nome, vita):
        self.nome = nome
        self.vita = vita

    def attacca(self):
        return 1

    def descrivi(self):
        return f"{self.nome} ({self.vita}) colpisce per {self.attacca()}"

class Drago(Nemico):
    def __init__(self, nome):
        super().__init__(nome, 300)

    def attacca(self):
        return super().attacca() * 10

class Slime(Nemico):
    pass

for n in [Slime("Gelo", 5), Drago("Byte")]:
    print(n.descrivi())
print(isinstance(Drago("X"), Nemico), isinstance(Slime("Y", 1), Drago))
```

# Suggerimenti
1. `Slime` non ridefinisce nulla: usa tutto di `Nemico`.
2. `Drago` chiama il costruttore del genitore con vita 300 e il suo attacco è 1 × 10.
3. `descrivi` è definito in `Nemico`, ma `self.attacca()` usa la versione dell'oggetto vero (polimorfismo).

# Soluzione
```
Gelo (5) colpisce per 1
Byte (300) colpisce per 10
True False
```
