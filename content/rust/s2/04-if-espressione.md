---
title: "if è un'espressione"
type: code
xp: 25
---

# Spiegazione
In Rust `if`/`else` **produce un valore**: si può assegnare a una variabile (non esiste l'operatore ternario).

```rust
let max = if a > b { a } else { b };
```

# Esempio
```rust
let n = 7;
let tipo = if n % 2 == 0 { "pari" } else { "dispari" };
println!("{tipo}");
```

# Esercizio
Completa `massimo3(a: i32, b: i32, c: i32) -> i32` usando `if` come espressione (senza `max`).

# Codice
```rust
fn massimo3(a: i32, b: i32, c: i32) -> i32 {
    // scrivi qui
    0
}
```

# Test
```rust
eq("in mezzo", massimo3(3, 9, 4), 9);
eq("ultimo", massimo3(1, 2, 3), 3);
eq("primo", massimo3(5, 5, -1), 5);
```

# Suggerimenti
1. `let m = if a > b { a } else { b };`
2. Poi confronta `m` con `c`.

# Soluzione
```rust
fn massimo3(a: i32, b: i32, c: i32) -> i32 {
    let m = if a > b { a } else { b };
    if m > c { m } else { c }
}
```
