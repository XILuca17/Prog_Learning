---
title: "Metodi"
type: code
xp: 25
---

# Spiegazione
I **metodi** sono funzioni della classe che lavorano sui dati dell'oggetto con `this`:

```javascript
class Conto {
  constructor() { this.saldo = 0; }
  deposita(x) { this.saldo += x; }
}
```

# Esempio
```javascript
class Contatore {
  constructor() { this.n = 0; }
  clic() { this.n++; }
}
const c = new Contatore();
c.clic();
console.log(c.n);
```

# Esercizio
Crea la classe `Eroe` (`constructor(nome)`, vita 100) con il metodo `colpito(danno)` che toglie vita (minimo 0) e restituisce la vita rimasta.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
const e = new Eroe("Ada");
eq("colpo", e.colpito(30), 70);
eq("minimo 0", e.colpito(500), 0);
```

# Suggerimenti
1. Nel metodo usa `this.vita`.
2. `this.vita = Math.max(0, this.vita - danno);`

# Soluzione
```javascript
class Eroe {
  constructor(nome) {
    this.nome = nome;
    this.vita = 100;
  }

  colpito(danno) {
    this.vita = Math.max(0, this.vita - danno);
    return this.vita;
  }
}
```
