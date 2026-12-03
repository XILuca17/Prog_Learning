---
title: "Riutilizzare il padre: super"
type: code
xp: 25
---

# Spiegazione
`super(...)` chiama il costruttore della classe madre (obbligatorio prima di usare `this`); `super.metodo()` chiama un suo metodo.

```javascript
class Mago extends Eroe {
  constructor(nome) {
    super(nome);      // nome e vita come un Eroe
    this.mana = 50;
  }
}
```

# Esempio
```javascript
class A {
  saluta() { return "ciao"; }
}
class B extends A {
  saluta() { return super.saluta() + "!"; }
}
console.log(new B().saluta());
```

# Esercizio
Data la classe `Eroe` (già scritta), crea `Mago extends Eroe` che con `super` riusa il costruttore e aggiunge `mana = 50`, più il metodo `incanta(costo)` che toglie mana e restituisce il mana rimasto.

# Codice
```javascript
class Eroe {
  constructor(nome) {
    this.nome = nome;
    this.vita = 100;
  }
}

// scrivi qui la classe Mago
```

# Test
```javascript
const m = new Mago("Merlo");
eq("nome ereditato", m.nome, "Merlo");
eq("vita ereditata", m.vita, 100);
eq("incantesimo", m.incanta(20), 30);
```

# Suggerimenti
1. `super(nome);` è la prima riga del costruttore.
2. Poi `this.mana = 50;`.

# Soluzione
```javascript
class Eroe {
  constructor(nome) {
    this.nome = nome;
    this.vita = 100;
  }
}

class Mago extends Eroe {
  constructor(nome) {
    super(nome);
    this.mana = 50;
  }

  incanta(costo) {
    this.mana -= costo;
    return this.mana;
  }
}
```
