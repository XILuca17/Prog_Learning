---
title: "Passi e conto alla rovescia"
type: code
xp: 25
---

# Spiegazione
```rust
for i in (0..=10).step_by(2) { }   // 0, 2, 4, ... 10
for i in (1..=5).rev() { }         // 5, 4, 3, 2, 1
```

Un **accumulatore** raccoglie il risultato giro dopo giro (deve essere `mut`).

# Esempio
```rust
let mut somma = 0;
for i in 1..=10 {
    somma += i;
}
println!("{somma}");
```

# Esercizio
Completa `somma_pari(n: i32) -> i32`: la somma dei pari da 2 a n, usando `step_by`.

# Codice
```rust
fn somma_pari(n: i32) -> i32 {
    // scrivi qui
    -1
}
```

# Test
```rust
eq("fino a 10", somma_pari(10), 30);
eq("fino a 7", somma_pari(7), 12);
eq("fino a 1", somma_pari(1), 0);
```

# Suggerimenti
1. `for i in (2..=n).step_by(2)`
2. Alla fine scrivi `totale` senza `;`.

# Soluzione
```rust
fn somma_pari(n: i32) -> i32 {
    let mut totale = 0;
    for i in (2..=n).step_by(2) {
        totale += i;
    }
    totale
}
```
