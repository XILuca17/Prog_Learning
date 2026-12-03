---
title: "Scorrere con gli indici"
type: code
xp: 25
---

# Spiegazione
```rust
for v in &voti { println!("{v}"); }
for i in 0..voti.len() { println!("{} {}", i, voti[i]); }
for (i, v) in voti.iter().enumerate() { println!("{i} {v}"); }
```

# Esempio
```rust
let zaino = vec!["spada", "mappa"];
for (i, o) in zaino.iter().enumerate() {
    println!("{}. {}", i + 1, o);
}
```

# Esercizio
Completa `posizioni_pari(v: &[i32]) -> i32`: la somma degli elementi nelle posizioni pari (0, 2, 4…), usando `enumerate()`.

# Codice
```rust
fn posizioni_pari(v: &[i32]) -> i32 {
    // scrivi qui
    -1
}
```

# Test
```rust
eq("cinque", posizioni_pari(&[10, 1, 20, 2, 30]), 60);
eq("vuoto", posizioni_pari(&[]), 0);
```

# Suggerimenti
1. `for (i, x) in v.iter().enumerate()`
2. Somma solo se `i % 2 == 0`.

# Soluzione
```rust
fn posizioni_pari(v: &[i32]) -> i32 {
    let mut s = 0;
    for (i, x) in v.iter().enumerate() {
        if i % 2 == 0 {
            s += x;
        }
    }
    s
}
```
