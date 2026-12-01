---
title: Classi moderne
type: fill
xp: 30
---

# Spiegazione
Le classi JavaScript supportano:

```javascript
class Conto {
  #saldo = 0;                 // campo PRIVATO: inaccessibile da fuori
  static creati = 0;          // proprietà della classe, non delle istanze

  constructor(titolare) {
    this.titolare = titolare;
    Conto.creati++;
  }
  get saldo() { return this.#saldo; }        // si legge come proprietà
  deposita(x) { this.#saldo += x; return this; }
  static confronta(a, b) { return a.saldo - b.saldo; }
}

class ContoPremium extends Conto {
  constructor(titolare, bonus) {
    super(titolare);          // obbligatorio prima di usare this
    this.deposita(bonus);
  }
}
```

# Esempio
```javascript
const c = new ContoPremium("Ada", 10).deposita(5);
console.log(c.saldo, Conto.creati);   // 15 1
// c.#saldo  → errore di sintassi: è privato
```

# Esercizio
Completa le classi `Forma`, `Rettangolo` e `Quadrato`.

# Codice
```javascript
class Forma {
  static contatore = 0;
  constructor(nome) {
    this.nome = nome;
    Forma.contatore++;
  }
  ___ descrizione() {
    return `${this.nome}: area ${this.area()}`;
  }
}

class Rettangolo ___ Forma {
  constructor(b, h, nome = "rettangolo") {
    ___(nome);
    this.b = b;
    this.h = h;
  }
  area() {
    return this.b * this.h;
  }
}

class Quadrato extends Rettangolo {
  constructor(lato) {
    super(lato, lato, "quadrato");
  }
}
```

# Test
```javascript
const prima = Forma.contatore;
const q = new Quadrato(3);
eq("descrizione", q.descrizione, "quadrato: area 9");
eq("rettangolo", new Rettangolo(2, 5).descrizione, "rettangolo: area 10");
eq("contatore statico", Forma.contatore - prima, 2);
check("ereditarietà", q instanceof Forma);
```

# Suggerimenti
1. `descrizione` si legge senza parentesi (`q.descrizione`): è un **getter**, si definisce con `get`.
2. Per ereditare si usa `extends`.
3. Nel costruttore della sottoclasse si chiama il costruttore del genitore con `super(...)`.

# Soluzione
```javascript
class Forma {
  static contatore = 0;
  constructor(nome) {
    this.nome = nome;
    Forma.contatore++;
  }
  get descrizione() {
    return `${this.nome}: area ${this.area()}`;
  }
}

class Rettangolo extends Forma {
  constructor(b, h, nome = "rettangolo") {
    super(nome);
    this.b = b;
    this.h = h;
  }
  area() {
    return this.b * this.h;
  }
}

class Quadrato extends Rettangolo {
  constructor(lato) {
    super(lato, lato, "quadrato");
  }
}
```
