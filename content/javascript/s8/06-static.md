---
title: "Metodi della classe: static"
type: code
xp: 25
---

# Spiegazione
Un metodo `static` appartiene alla **classe**, non ai singoli oggetti: si chiama con `NomeClasse.metodo()`. Spesso serve per creare oggetti in modo comodo.

```javascript
class Colore {
  constructor(r, g, b) { this.r = r; this.g = g; this.b = b; }
  static rosso() { return new Colore(255, 0, 0); }
}
Colore.rosso();
```

# Esempio
```javascript
class Dado {
  static facce() { return 6; }
}
console.log(Dado.facce());
```

# Esercizio
Crea la classe `Moneta` con `constructor(valore)` e il metodo statico `daCentesimi(c)` che crea una `Moneta` con valore `c / 100`.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
const m = Moneta.daCentesimi(250);
check("è una Moneta", m instanceof Moneta);
eq("valore", m.valore, 2.5);
```

# Suggerimenti
1. `static daCentesimi(c) { ... }`
2. Restituisce `new Moneta(c / 100)`.

# Soluzione
```javascript
class Moneta {
  constructor(valore) {
    this.valore = valore;
  }

  static daCentesimi(c) {
    return new Moneta(c / 100);
  }
}
```
