---
title: "Riassumere: sum, count, fold"
type: code
xp: 25
---

# Spiegazione
```rust
v.iter().sum::<i32>()                    // la somma
v.iter().filter(|&&x| x > 5).count()     // quanti
v.iter().fold(0, |acc, x| acc + x * x)   // accumula come vuoi tu
v.iter().any(|&x| x < 0)                 // almeno uno?
v.iter().all(|&x| x > 0)                 // tutti?
```

# Esempio
```rust
let v = vec![4, 5, 6];
println!("{} {}", v.iter().sum::<i32>(), v.iter().fold(1, |a, x| a * x));
```

# Esercizio
Completa `somma_quadrati(v: &[i32]) -> i32` con `fold` e `tutti_positivi(v: &[i32]) -> bool` con `all`.

# Codice
```rust
fn somma_quadrati(v: &[i32]) -> i32 {
    // scrivi qui
    -1
}

fn tutti_positivi(v: &[i32]) -> bool {
    // scrivi qui
    false
}
```

# Test
```rust
eq("quadrati", somma_quadrati(&[1, 2, 3]), 14);
eq("vuoto", somma_quadrati(&[]), 0);
eq("positivi", tutti_positivi(&[1, 5]), true);
eq("non tutti", tutti_positivi(&[1, -5]), false);
```

# Suggerimenti
1. `v.iter().fold(0, |acc, x| acc + x * x)`
2. `v.iter().all(|&x| x > 0)`

# Soluzione
```rust
fn somma_quadrati(v: &[i32]) -> i32 {
    v.iter().fold(0, |acc, x| acc + x * x)
}

fn tutti_positivi(v: &[i32]) -> bool {
    v.iter().all(|&x| x > 0)
}
```
