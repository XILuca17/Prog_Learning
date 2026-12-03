---
title: "Finché è vero: while"
type: code
xp: 25
---

# Spiegazione
```rust
let mut n = 1;
while n < 100 {
    n *= 2;
}
```

# Esempio
```rust
let mut vite = 3;
while vite > 0 {
    println!("{vite}");
    vite -= 1;
}
```

# Esercizio
Completa `anni_per_raddoppio(iniziali: f64) -> i32`: ogni anno +10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?

# Codice
```rust
fn anni_per_raddoppio(iniziali: f64) -> i32 {
    // scrivi qui
    0
}
```

# Test
```rust
eq("da 100", anni_per_raddoppio(100.0), 8);
eq("da 1", anni_per_raddoppio(1.0), 8);
```

# Suggerimenti
1. Copia in un `let mut soldi`.
2. In Rust non c'è `++`: usa `anni += 1`.

# Soluzione
```rust
fn anni_per_raddoppio(iniziali: f64) -> i32 {
    let mut soldi = iniziali;
    let mut anni = 0;
    while soldi < iniziali * 2.0 {
        soldi *= 1.1;
        anni += 1;
    }
    anni
}
```
