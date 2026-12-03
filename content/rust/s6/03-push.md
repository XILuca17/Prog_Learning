---
title: "Aggiungere: push"
type: code
xp: 25
---

# Spiegazione
Un vettore `mut` si può far crescere:

```rust
let mut zaino: Vec<String> = Vec::new();
zaino.push(String::from("spada"));
zaino.pop();       // toglie l'ultimo: Some(...) oppure None
```

# Esempio
```rust
let mut n = vec![1, 2];
n.push(3);
println!("{:?}", n);
```

# Esercizio
Completa `pari(numeri: &[i32]) -> Vec<i32>`: un nuovo vettore con i soli pari (con un ciclo e `push`).

# Codice
```rust
fn pari(numeri: &[i32]) -> Vec<i32> {
    // scrivi qui
    numeri.to_vec()
}
```

# Test
```rust
eq("pari", pari(&[1, 2, 3, 4, 6]), vec![2, 4, 6]);
eq("nessuno", pari(&[1, 3]), vec![]);
```

# Suggerimenti
1. `let mut r = Vec::new();`
2. `r.push(n)` se è pari.

# Soluzione
```rust
fn pari(numeri: &[i32]) -> Vec<i32> {
    let mut r = Vec::new();
    for &n in numeri {
        if n % 2 == 0 {
            r.push(n);
        }
    }
    r
}
```
