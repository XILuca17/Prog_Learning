---
title: "Boss: lo zoo dei mostri"
type: boss
xp: 150
---

# Spiegazione
Il Domatore di Classi ha liberato i mostri dallo zoo! Per riportare l'ordine serve un vero progetto a oggetti: **classi base, ereditarietà, metodi speciali e polimorfismo**.

# Esempio
```python
class Base:
    def suono(self):
        raise NotImplementedError

class Cane(Base):
    def suono(self):
        return "bau"
```

# Esercizio
Modella lo zoo con una classe base `Mostro` e due sottoclassi, poi una classe `Zoo` che li gestisce.

# Codice
```python
class Mostro:
    pass


class Volante(Mostro):
    pass


class Acquatico(Mostro):
    pass


class Zoo:
    pass
```

# Fase 1
`Mostro(nome, cibo)`: salva nome e cibo giornaliero (kg). `str(m)` restituisce `"nome (tipo)"`, dove il tipo è restituito dal metodo `tipo()`: `"mostro"` per la classe base, `"volante"` per `Volante` e `"acquatico"` per `Acquatico`.

# Test 1
```python
eq("base", str(Mostro("Gnomo", 1)), "Gnomo (mostro)")
eq("volante", str(Volante("Grifo", 4)), "Grifo (volante)")
eq("acquatico", str(Acquatico("Kraken", 30)), "Kraken (acquatico)")
check("ereditarietà", isinstance(Volante("x", 1), Mostro))
```

# Fase 2
I volanti mangiano il cibo indicato, gli acquatici il **doppio**. Aggiungi il metodo `cibo_giornaliero()` (polimorfismo!) e fai sì che due mostri siano uguali (`==`) se hanno stesso nome e stessa classe.

# Test 2
```python
eq("cibo volante", Volante("Grifo", 4).cibo_giornaliero(), 4)
eq("cibo acquatico", Acquatico("Kraken", 30).cibo_giornaliero(), 60)
check("uguali", Volante("A", 1) == Volante("A", 9))
check("classi diverse", not (Volante("A", 1) == Acquatico("A", 1)))
```

# Fase 3
`Zoo()` con `aggiungi(m)` (ignora i duplicati secondo `==`), `len(zoo)`, `cibo_totale()` e `per_tipo()` → dizionario `tipo → lista dei nomi in ordine alfabetico`.

# Test 3
```python
z = Zoo()
z.aggiungi(Volante("Grifo", 4))
z.aggiungi(Acquatico("Kraken", 30))
z.aggiungi(Volante("Arpia", 2))
z.aggiungi(Volante("Grifo", 4))
eq("niente duplicati", len(z), 3)
eq("cibo totale", z.cibo_totale(), 4 + 60 + 2)
eq("per tipo", z.per_tipo(), {"volante": ["Arpia", "Grifo"], "acquatico": ["Kraken"]})
```

# Suggerimenti
1. In `Mostro` definisci `tipo()` che restituisce `"mostro"` e `__str__` che usa `self.tipo()`; nelle sottoclassi ridefinisci solo `tipo()`.
2. `__eq__` può confrontare `type(self) == type(altro) and self.nome == altro.nome`. `Acquatico` ridefinisce `cibo_giornaliero` usando `super()`.
3. `Zoo` tiene una lista; `aggiungi` controlla `if m not in self.mostri` (che usa `__eq__`) e `__len__` restituisce la lunghezza della lista.

# Soluzione
```python
class Mostro:
    def __init__(self, nome, cibo):
        self.nome = nome
        self.cibo = cibo

    def tipo(self):
        return "mostro"

    def cibo_giornaliero(self):
        return self.cibo

    def __str__(self):
        return f"{self.nome} ({self.tipo()})"

    def __eq__(self, altro):
        return type(self) == type(altro) and self.nome == altro.nome


class Volante(Mostro):
    def tipo(self):
        return "volante"


class Acquatico(Mostro):
    def tipo(self):
        return "acquatico"

    def cibo_giornaliero(self):
        return super().cibo_giornaliero() * 2


class Zoo:
    def __init__(self):
        self.mostri = []

    def aggiungi(self, m):
        if m not in self.mostri:
            self.mostri.append(m)

    def __len__(self):
        return len(self.mostri)

    def cibo_totale(self):
        return sum(m.cibo_giornaliero() for m in self.mostri)

    def per_tipo(self):
        gruppi = {}
        for m in self.mostri:
            gruppi.setdefault(m.tipo(), []).append(m.nome)
        return {t: sorted(nomi) for t, nomi in gruppi.items()}
```
