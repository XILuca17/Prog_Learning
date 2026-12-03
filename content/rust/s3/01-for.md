---
title: "Il ciclo for"
type: code
xp: 25
---

# Spiegazione
`for` scorre un **intervallo**: `1..=5` va da 1 a 5 inclusi, `0..5` da 0 a 4.

```rust
for i in 1..=3 {
    println!("giro {i}");
}
```

# Esempio
```rust
for i in 1..=3 {
    println!("{}", i * 10);
}
```

# Esercizio
Stampa i numeri da 1 a 5, uno per riga.

# Codice
```rust
fn main() {
    // scrivi qui
}
```

# Output atteso
```
1
2
3
4
5
```

# Suggerimenti
1. `for i in 1..=5`
2. `println!("{i}");`

# Soluzione
```rust
fn main() {
    for i in 1..=5 {
        println!("{i}");
    }
}
```
