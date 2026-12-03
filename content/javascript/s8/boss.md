---
title: "Boss: l'arena degli oggetti"
type: boss
xp: 120
---

# Spiegazione
Nell'arena combattono oggetti: costruisci le classi una fase alla volta.

# Esempio
```javascript
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```javascript
// scrivi qui
```

# Fase 1
Crea `Combattente` con `nome`, `vita`, `forza` (dal costruttore), il metodo `vivo()`, `subisci(danno)` (vita minima 0) e `colpisci(altro)` che fa subire all'altro la propria forza.

# Test 1
```javascript
const a = new Combattente("A", 30, 10);
const b = new Combattente("B", 15, 4);
a.colpisci(b);
eq("colpo", b.vita, 5);
a.colpisci(b);
eq("minimo 0", b.vita, 0);
eq("sconfitto", b.vivo(), false);
```

# Suggerimenti 1
1. `subisci(d) { this.vita = Math.max(0, this.vita - d); }`
2. `colpisci(altro) { altro.subisci(this.forza); }`

# Fase 2
Crea `Golem extends Combattente` che subisce **metà** dei danni (arrotondata per difetto) usando `super.subisci`.

# Test 2
```javascript
const g = new Golem("G", 40, 3);
new Combattente("X", 10, 10).colpisci(g);
eq("metà danno", g.vita, 35);
```

# Suggerimenti 2
1. Ridefinisci `subisci(danno)` nel Golem.
2. `super.subisci(Math.floor(danno / 2));`

# Fase 3
Aggiungi il getter `stato` (`"A: 30 PV"`) e la funzione `duello(a, b)`: colpiscono a turno (prima `a`) finché uno cade; restituisce il nome del vincitore.

# Test 3
```javascript
eq("stato", new Combattente("A", 30, 1).stato, "A: 30 PV");
eq("duello", duello(new Combattente("Ada", 20, 8), new Combattente("Bob", 30, 5)), "Ada");
```

# Suggerimenti 3
1. `while (a.vivo() && b.vivo())` con due colpi per giro.
2. Controlla `b.vivo()` prima che `b` risponda.

# Suggerimenti
1. `subisci(d) { this.vita = Math.max(0, this.vita - d); }`
2. `colpisci(altro) { altro.subisci(this.forza); }`

# Soluzione
```javascript
class Combattente {
  constructor(nome, vita, forza) {
    this.nome = nome;
    this.vita = vita;
    this.forza = forza;
  }

  vivo() {
    return this.vita > 0;
  }

  subisci(danno) {
    this.vita = Math.max(0, this.vita - danno);
  }

  colpisci(altro) {
    altro.subisci(this.forza);
  }

  get stato() {
    return `${this.nome}: ${this.vita} PV`;
  }
}

class Golem extends Combattente {
  subisci(danno) {
    super.subisci(Math.floor(danno / 2));
  }
}

function duello(a, b) {
  while (a.vivo() && b.vivo()) {
    a.colpisci(b);
    if (b.vivo()) b.colpisci(a);
  }
  return a.vivo() ? a.nome : b.nome;
}
```
