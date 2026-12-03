---
title: "Proprietà calcolate: get"
type: code
xp: 25
---

# Spiegazione
Un **getter** (`get`) è un metodo che si legge come una proprietà, senza parentesi:

```javascript
class Rettangolo {
  constructor(b, h) { this.b = b; this.h = h; }
  get area() { return this.b * this.h; }
}
new Rettangolo(2, 3).area;   // 6
```

# Esempio
```javascript
class Cerchio {
  constructor(r) { this.r = r; }
  get diametro() { return this.r * 2; }
}
console.log(new Cerchio(5).diametro);
```

# Esercizio
Crea la classe `Mostro` con `nome` e `livello` e il getter `descrizione` che restituisce ad esempio `Slime (lv 3)`.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("descrizione", new Mostro("Slime", 3).descrizione, "Slime (lv 3)");
```

# Suggerimenti
1. `get descrizione() { return ...; }`
2. Una template string con `this.nome` e `this.livello`.

# Soluzione
```javascript
class Mostro {
  constructor(nome, livello) {
    this.nome = nome;
    this.livello = livello;
  }

  get descrizione() {
    return `${this.nome} (lv ${this.livello})`;
  }
}
```
