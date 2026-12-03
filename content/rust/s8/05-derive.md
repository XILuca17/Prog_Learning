---
title: "Comportamenti automatici: derive"
type: code
xp: 25
---

# Spiegazione
Con `#[derive(...)]` Rust scrive da solo alcuni tratti comuni:

- `Debug`: stampa con `{:?}`
- `Clone`: permette `.clone()`
- `PartialEq`: permette `==`

```rust
#[derive(Debug, Clone, PartialEq)]
struct Punto { x: i32, y: i32 }

Punto { x: 1, y: 2 } == Punto { x: 1, y: 2 }   // true
```

# Esempio
```rust
#[derive(Debug)]
struct Punto { x: i32, y: i32 }

fn main() {
    println!("{:?}", Punto { x: 1, y: 2 });
}
```

# Esercizio
Crea la struct `Oggetto` (`nome: String`, `prezzo: i32`, `quantita: i32`) con `#[derive(Debug, Clone, PartialEq)]` e il metodo `totale(&self) -> i32`.

# Codice
```rust
// scrivi qui la struct Oggetto
```

# Test
```rust
let o = Oggetto { nome: "pozione".to_string(), prezzo: 5, quantita: 3 };
eq("totale", o.totale(), 15);
let mut copia = o.clone();
eq("uguali", copia.clone(), o.clone());
copia.quantita = 10;
eq("copia indipendente", copia.totale() + o.totale(), 65);
```

# Suggerimenti
1. `#[derive(Debug, Clone, PartialEq)]` sopra la struct.
2. Il metodo va in un `impl`.

# Soluzione
```rust
#[derive(Debug, Clone, PartialEq)]
struct Oggetto {
    nome: String,
    prezzo: i32,
    quantita: i32,
}

impl Oggetto {
    fn totale(&self) -> i32 {
        self.prezzo * self.quantita
    }
}
```
