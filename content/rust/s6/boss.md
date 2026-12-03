---
title: "Boss: il quartiermastro"
type: boss
xp: 120
---

# Spiegazione
Il quartiermastro gestisce l'inventario della nave.

# Esempio
```rust
fn main() {
    // scrivi qui
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```rust
// scrivi qui le funzioni
```

# Fase 1
Scrivi `media(v: &[i32]) -> f64` (0 se vuoto).

# Test 1
```rust
eq("media", media(&[6, 7, 8, 10]), 7.75);
eq("vuoto", media(&[]), 0.0);
```

# Suggerimenti 1
1. `v.is_empty()`
2. Somma e dividi con `as f64`.

# Fase 2
Aggiungi `conta(v: &[i32], x: i32) -> usize`.

# Test 2
```rust
eq("tre 1", conta(&[1, 3, 1, 1], 1), 3);
eq("nessuno", conta(&[2], 9), 0);
```

# Suggerimenti 2
1. Un ciclo e un contatore.
2. `for &n in v`

# Fase 3
Aggiungi `unisci_ordinate(a: &[i32], b: &[i32]) -> Vec<i32>`: tutti gli elementi, ordinati.

# Test 3
```rust
eq("unite", unisci_ordinate(&[5, 1], &[3, 9]), vec![1, 3, 5, 9]);
```

# Suggerimenti 3
1. `let mut r = a.to_vec(); r.extend_from_slice(b);`
2. Poi `r.sort()`.

# Suggerimenti
1. `v.is_empty()`
2. Somma e dividi con `as f64`.

# Soluzione
```rust
fn media(v: &[i32]) -> f64 {
    if v.is_empty() {
        return 0.0;
    }
    let mut s = 0;
    for x in v {
        s += x;
    }
    s as f64 / v.len() as f64
}

fn conta(v: &[i32], x: i32) -> usize {
    let mut c = 0;
    for &n in v {
        if n == x {
            c += 1;
        }
    }
    c
}

fn unisci_ordinate(a: &[i32], b: &[i32]) -> Vec<i32> {
    let mut r = a.to_vec();
    r.extend_from_slice(b);
    r.sort();
    r
}
```
