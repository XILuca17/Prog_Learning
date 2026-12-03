---
title: "Vettori: Vec"
type: code
xp: 25
---

# Spiegazione
Un `Vec` è una lista che può crescere. Si crea con la macro `vec!`; gli indici partono da 0 e sono di tipo `usize`:

```rust
let voti = vec![7, 9, 6];
voti[0]          // 7
voti.len()       // 3
voti.is_empty()  // false
voti.last()      // Some(&6)
```

Una funzione che deve solo leggere un vettore lo riceve come `&[i32]` (o `&Vec<i32>`).

# Esempio
```rust
let n = vec![4, 8, 15];
println!("{}", n[1] + n[2]);
```

# Esercizio
Completa `ultimo(v: &[i32]) -> i32`: l'ultimo elemento, oppure -1 se è vuoto.

# Codice
```rust
fn ultimo(v: &[i32]) -> i32 {
    // scrivi qui
    0
}
```

# Test
```rust
eq("tre", ultimo(&[4, 8, 15]), 15);
eq("vuoto", ultimo(&[]), -1);
```

# Suggerimenti
1. `v.is_empty()`
2. L'ultimo è `v[v.len() - 1]`.

# Soluzione
```rust
fn ultimo(v: &[i32]) -> i32 {
    if v.is_empty() {
        return -1;
    }
    v[v.len() - 1]
}
```
