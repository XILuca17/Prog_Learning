---
title: "Boss: l'arena delle struct"
type: boss
xp: 120
---

# Spiegazione
Nell'arena combattono struct.

# Esempio
```rust
fn main() {
    // scrivi qui
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```rust
use std::fmt;

// scrivi qui la struct Combattente e la funzione duello
```

# Fase 1
Crea la struct `Combattente` (`nome: String`, `vita: i32`, `forza: i32`) con `new(nome: &str, vita: i32, forza: i32)`, `vivo(&self) -> bool` e `subisci(&mut self, d: i32)` (vita minima 0).

# Test 1
```rust
let mut c = Combattente::new("A", 30, 10);
c.subisci(12);
eq("vita", c.vita, 18);
c.subisci(100);
eq("minimo 0", c.vita, 0);
eq("sconfitto", c.vivo(), false);
```

# Suggerimenti 1
1. `impl Combattente { fn new(...) -> Self { ... } }`
2. `self.vita = (self.vita - d).max(0);`

# Fase 2
Aggiungi `colpisci(&self, altro: &mut Combattente)` e implementa `Display` → `"A: 30 PV"`.

# Test 2
```rust
let a = Combattente::new("A", 30, 10);
let mut b = Combattente::new("B", 15, 4);
a.colpisci(&mut b);
eq("colpo", b.vita, 5);
eq("display", a.to_string(), "A: 30 PV".to_string());
```

# Suggerimenti 2
1. `altro.subisci(self.forza);`
2. `impl fmt::Display for Combattente`

# Fase 3
Scrivi `duello(mut a: Combattente, mut b: Combattente) -> String`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore.

# Test 3
```rust
eq("duello", duello(Combattente::new("Ada", 20, 8), Combattente::new("Bob", 30, 5)), "Ada".to_string());
```

# Suggerimenti 3
1. `while a.vivo() && b.vivo()`
2. b risponde solo se è vivo.

# Suggerimenti
1. `impl Combattente { fn new(...) -> Self { ... } }`
2. `self.vita = (self.vita - d).max(0);`

# Soluzione
```rust
use std::fmt;

struct Combattente {
    nome: String,
    vita: i32,
    forza: i32,
}

impl Combattente {
    fn new(nome: &str, vita: i32, forza: i32) -> Self {
        Combattente { nome: nome.to_string(), vita, forza }
    }

    fn vivo(&self) -> bool {
        self.vita > 0
    }

    fn subisci(&mut self, d: i32) {
        self.vita = (self.vita - d).max(0);
    }

    fn colpisci(&self, altro: &mut Combattente) {
        altro.subisci(self.forza);
    }
}

impl fmt::Display for Combattente {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{}: {} PV", self.nome, self.vita)
    }
}

fn duello(mut a: Combattente, mut b: Combattente) -> String {
    while a.vivo() && b.vivo() {
        a.colpisci(&mut b);
        if b.vivo() {
            b.colpisci(&mut a);
        }
    }
    if a.vivo() { a.nome } else { b.nome }
}
```
