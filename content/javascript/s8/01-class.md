---
title: "Una classe e i suoi oggetti"
type: code
xp: 25
---

# Spiegazione
Una **classe** è uno stampo per creare oggetti con `new`. Il `constructor` prepara ogni nuovo oggetto; `this` è l'oggetto stesso:

```javascript
class Eroe {
  constructor(nome) {
    this.nome = nome;
    this.vita = 100;
  }
}
const ada = new Eroe("Ada");
```

# Esempio
```javascript
class Punto {
  constructor(x, y) {
    this.x = x;
    this.y = y;
  }
}
console.log(new Punto(3, 4).x);
```

# Esercizio
Crea la classe `Pozione` con `constructor(nome, potenza)` che salva i due valori e la proprietà `usata` che parte da `false`.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
const p = new Pozione("cura", 20);
eq("nome", p.nome, "cura");
eq("potenza", p.potenza, 20);
eq("non usata", p.usata, false);
```

# Suggerimenti
1. `constructor(nome, potenza) { ... }`
2. Salva con `this.nome = nome;` ecc.

# Soluzione
```javascript
class Pozione {
  constructor(nome, potenza) {
    this.nome = nome;
    this.potenza = potenza;
    this.usata = false;
  }
}
```
