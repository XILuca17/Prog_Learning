---
title: "Funzioni e costanti associate"
type: code
xp: 25
---

# Spiegazione
In un `impl` si possono mettere anche **costanti** e funzioni **senza** `self` (associate al tipo, come `new`). Si usano con `Tipo::nome`:

```rust
impl Eroe {
    const VITA_MASSIMA: i32 = 100;
    fn mago(nome: &str) -> Self { ... }
}
Eroe::VITA_MASSIMA
```

# Esempio
```rust
struct Dado;

impl Dado {
    const FACCE: u32 = 6;
}
```

# Esercizio
Crea la struct `Colore` (`r`, `g`, `b`: `u8`) con `#[derive(Debug, PartialEq)]`, la costante `Colore::NERO` e la funzione associata `grigio(livello: u8) -> Colore` (tre valori uguali).

# Codice
```rust
// scrivi qui la struct Colore e il suo impl
```

# Test
```rust
eq("nero", Colore::NERO, Colore { r: 0, g: 0, b: 0 });
eq("grigio", Colore::grigio(128), Colore { r: 128, g: 128, b: 128 });
```

# Suggerimenti
1. `const NERO: Colore = Colore { r: 0, g: 0, b: 0 };` dentro `impl`.
2. `fn grigio(livello: u8) -> Colore` senza `self`.

# Soluzione
```rust
#[derive(Debug, PartialEq)]
struct Colore {
    r: u8,
    g: u8,
    b: u8,
}

impl Colore {
    const NERO: Colore = Colore { r: 0, g: 0, b: 0 };

    fn grigio(livello: u8) -> Colore {
        Colore { r: livello, g: livello, b: livello }
    }
}
```
