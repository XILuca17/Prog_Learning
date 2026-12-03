---
title: "Più risultati: tuple"
type: code
xp: 25
---

# Spiegazione
Una funzione può restituire **più valori** in una **tupla**; chi la chiama può separarli:

```rust
fn dividi(a: i32, b: i32) -> (i32, i32) {
    (a / b, a % b)
}
let (q, r) = dividi(17, 5);   // q = 3, r = 2
let t = dividi(17, 5);
t.0                           // 3
```

# Esempio
```rust
let punto = (3, 4);
println!("{}", punto.0 + punto.1);
```

# Esercizio
Scrivi `min_max(v: &[i32]) -> (i32, i32)` (il minimo e il massimo) con un ciclo. `&[i32]` è una lista di interi in prestito.

# Codice
```rust
fn min_max(v: &[i32]) -> (i32, i32) {
    // scrivi qui
    (0, 0)
}
```

# Test
```rust
eq("min e max", min_max(&[4, -2, 9, 3]), (-2, 9));
eq("uno solo", min_max(&[7]), (7, 7));
```

# Suggerimenti
1. Parti dal primo elemento per entrambi.
2. `for &x in v` prende i valori.

# Soluzione
```rust
fn min_max(v: &[i32]) -> (i32, i32) {
    let mut lo = v[0];
    let mut hi = v[0];
    for &x in v {
        if x < lo {
            lo = x;
        }
        if x > hi {
            hi = x;
        }
    }
    (lo, hi)
}
```
