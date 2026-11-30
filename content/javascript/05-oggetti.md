---
title: Oggetti e classi
type: order
xp: 30
---

# Spiegazione
Un **oggetto** raggruppa dati con un nome: `const eroe = { nome: "Ada", vite: 3 };` e si legge con `eroe.nome`.

Una **classe** è uno stampo per creare oggetti dello stesso tipo:

```javascript
class Contatore {
  constructor() {
    this.valore = 0;
  }
  incrementa() {
    this.valore++;
  }
}
const c = new Contatore();
c.incrementa();
```

`constructor` viene chiamato da `new`; `this` è l'oggetto che stai costruendo.

# Esempio
```javascript
class Cane {
  constructor(nome) {
    this.nome = nome;
  }
  abbaia() {
    return `${this.nome}: Bau!`;
  }
}
console.log(new Cane("Fido").abbaia());
```

# Esercizio
Riordina le righe per costruire la classe `Salvadanaio` con:
- `constructor()` che parte da saldo 0
- `deposita(euro)` che aggiunge al saldo
- `preleva(euro)` che toglie dal saldo **solo se** ci sono abbastanza soldi (restituisce `true` se ci riesce, altrimenti `false`)

# Codice
```javascript
class Salvadanaio {
  constructor() {
    this.saldo = 0;
  }
  deposita(euro) {
    this.saldo += euro;
  }
  preleva(euro) {
    if (euro > this.saldo) {
      return false;
    }
    this.saldo -= euro;
    return true;
  }
}
```

# Test
```javascript
const s = new Salvadanaio();
eq("parte da 0", s.saldo, 0);
s.deposita(10);
eq("dopo il deposito", s.saldo, 10);
eq("prelievo possibile", s.preleva(4), true);
eq("saldo aggiornato", s.saldo, 6);
eq("prelievo troppo grande", s.preleva(50), false);
eq("saldo invariato", s.saldo, 6);
```

# Suggerimenti
1. La prima riga è `class Salvadanaio {` e l'ultima è la `}` che chiude la classe (senza rientro).
2. Ogni metodo ha la sua riga di apertura e una `}` con lo stesso rientro.
3. In `preleva`, il controllo `if (euro > this.saldo)` va **prima** della sottrazione.

# Soluzione
```javascript
class Salvadanaio {
  constructor() {
    this.saldo = 0;
  }
  deposita(euro) {
    this.saldo += euro;
  }
  preleva(euro) {
    if (euro > this.saldo) {
      return false;
    }
    this.saldo -= euro;
    return true;
  }
}
```
