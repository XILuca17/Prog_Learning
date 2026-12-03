---
title: "Ordinare"
type: code
xp: 25
---

# Spiegazione
- `v.sort()` ordina **sul posto** (serve `mut`)
- `v.reverse()` rovescia
- `v.dedup()` toglie i doppioni **consecutivi** (dopo `sort`, tutti)
- `v.to_vec()` copia un `&[i32]` in un nuovo `Vec`

# Esempio
```rust
let mut v = vec![5, 20, 3];
v.sort();
println!("{:?}", v);
```

# Esercizio
Completa `podio(punteggi: &[i32]) -> Vec<i32>`: i 3 punteggi più alti, dal più alto.

# Codice
```rust
fn podio(punteggi: &[i32]) -> Vec<i32> {
    // scrivi qui
    punteggi.to_vec()
}
```

# Test
```rust
let p = vec![40, 90, 10, 70, 85];
eq("podio", podio(&p), vec![90, 85, 70]);
eq("originale", p, vec![40, 90, 10, 70, 85]);
```

# Suggerimenti
1. Copia con `to_vec()`, poi `sort()` e `reverse()`.
2. `truncate(3)` tiene i primi 3.

# Soluzione
```rust
fn podio(punteggi: &[i32]) -> Vec<i32> {
    let mut c = punteggi.to_vec();
    c.sort();
    c.reverse();
    c.truncate(3);
    c
}
```
