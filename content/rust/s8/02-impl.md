---
title: "Metodi: impl e new"
type: code
xp: 25
---

# Spiegazione
I metodi si scrivono in un blocco `impl`. Per convenzione il costruttore si chiama `new` e si chiama con `Tipo::new(...)`; i metodi che leggono ricevono `&self`:

```rust
struct Rettangolo { base: i32, altezza: i32 }

impl Rettangolo {
    fn new(base: i32, altezza: i32) -> Self {
        Rettangolo { base, altezza }
    }
    fn area(&self) -> i32 {
        self.base * self.altezza
    }
}
Rettangolo::new(3, 4).area()   // 12
```

# Esempio
```rust
struct Moneta { valore: i32 }

impl Moneta {
    fn doppio(&self) -> i32 { self.valore * 2 }
}
```

# Esercizio
Crea la `struct Rettangolo` con `new`, `area`, `perimetro` e `quadrato`.

# Codice
```rust
// scrivi qui la struct Rettangolo e il suo impl
```

# Test
```rust
let r = Rettangolo::new(3, 4);
eq("area", r.area(), 12);
eq("perimetro", r.perimetro(), 14);
eq("non quadrato", r.quadrato(), false);
eq("quadrato", Rettangolo::new(2, 2).quadrato(), true);
```

# Suggerimenti
1. `impl Rettangolo { fn new(...) -> Self { ... } }`
2. Nei metodi si usa `self.base`.

# Soluzione
```rust
struct Rettangolo {
    base: i32,
    altezza: i32,
}

impl Rettangolo {
    fn new(base: i32, altezza: i32) -> Self {
        Rettangolo { base, altezza }
    }

    fn area(&self) -> i32 {
        self.base * self.altezza
    }

    fn perimetro(&self) -> i32 {
        2 * (self.base + self.altezza)
    }

    fn quadrato(&self) -> bool {
        self.base == self.altezza
    }
}
```
