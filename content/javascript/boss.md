---
title: "Boss: la lista delle missioni"
type: boss
xp: 100
---

# Spiegazione
Il boss di JavaScript è un **gestore di missioni** (una to-do list da avventuriero). Userai classi, array, oggetti, `filter`, `map` e `find`.

# Esempio
```javascript
const missioni = [{ id: 1, titolo: "Salva il villaggio", fatta: false }];
const m = missioni.find(x => x.id === 1);
m.fatta = true;
```

# Esercizio
Crea la classe `Diario` con:

1. `aggiungi(titolo, premio)` → crea una missione `{ id, titolo, premio, fatta: false }` con `id` che parte da 1 e cresce di 1 a ogni aggiunta; restituisce l'`id`.
2. `completa(id)` → segna la missione come fatta; restituisce `true`, oppure `false` se l'id non esiste o era già fatta.
3. `daFare()` → array dei **titoli** delle missioni non ancora fatte.
4. `tesoro()` → somma dei premi delle missioni fatte.

# Codice
```javascript
class Diario {
  constructor() {
    this.missioni = [];
  }
}
```

# Test
```javascript
const d = new Diario();
eq("primo id", d.aggiungi("Sconfiggi lo slime", 10), 1);
eq("secondo id", d.aggiungi("Trova la chiave", 25), 2);
d.aggiungi("Apri il forziere", 40);
eq("tre da fare", d.daFare(), ["Sconfiggi lo slime", "Trova la chiave", "Apri il forziere"]);
eq("completa 2", d.completa(2), true);
eq("non due volte", d.completa(2), false);
eq("id inesistente", d.completa(99), false);
eq("da fare dopo", d.daFare(), ["Sconfiggi lo slime", "Apri il forziere"]);
eq("tesoro 25", d.tesoro(), 25);
d.completa(3);
eq("tesoro 65", d.tesoro(), 65);
```

# Suggerimenti
1. Per gli id puoi usare `this.missioni.length + 1` (le missioni non vengono mai cancellate).
2. In `completa` usa `this.missioni.find(m => m.id === id)` e controlla se è `undefined` o già fatta.
3. `daFare` = `filter` (non fatte) + `map` (solo il titolo); `tesoro` = `filter` (fatte) + `reduce`.

# Soluzione
```javascript
class Diario {
  constructor() {
    this.missioni = [];
  }
  aggiungi(titolo, premio) {
    const id = this.missioni.length + 1;
    this.missioni.push({ id, titolo, premio, fatta: false });
    return id;
  }
  completa(id) {
    const m = this.missioni.find(x => x.id === id);
    if (!m || m.fatta) return false;
    m.fatta = true;
    return true;
  }
  daFare() {
    return this.missioni.filter(m => !m.fatta).map(m => m.titolo);
  }
  tesoro() {
    return this.missioni.filter(m => m.fatta).reduce((s, m) => s + m.premio, 0);
  }
}
```
