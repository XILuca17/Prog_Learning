---
title: "Cicli annidati"
type: code
xp: 25
---

# Spiegazione
```rust
for r in 1..=2 {
    for c in 1..=3 {
        print!("{} ", r * c);
    }
    println!();
}
```

# Esempio
```rust
for i in 1..=3 {
    println!("{}", "*".repeat(i));
}
```

# Esercizio
Stampa la piramide rovesciata di 4 righe (`****`, `***`, `**`, `*`) con **due cicli annidati** (senza `repeat`).

# Codice
```rust
fn main() {
    // scrivi qui
}
```

# Output atteso
```
****
***
**
*
```

# Suggerimenti
1. Il ciclo esterno: `for r in (1..=4).rev()`.
2. Quello interno stampa `*` con `print!`.

# Soluzione
```rust
fn main() {
    for r in (1..=4).rev() {
        for _ in 0..r {
            print!("*");
        }
        println!();
    }
}
```
