---
title: "Forse un valore: Option"
type: code
xp: 25
---

# Spiegazione
Rust non ha `null`: un valore che può mancare è un `Option`, che vale `Some(valore)` oppure `None`.

```rust
fn dimezza(n: i32) -> Option<i32> {
    if n % 2 == 0 { Some(n / 2) } else { None }
}
if let Some(x) = dimezza(8) { println!("{x}"); }
dimezza(7).unwrap_or(0)    // 0
```

# Esempio
```rust
let v = vec![3, 8, 5];
println!("{:?} {:?}", v.first(), v.get(9));
```

# Esercizio
Scrivi `primo_pari(v: &[i32]) -> Option<i32>` (il primo pari, `None` se non c'è) e `doppio_del_primo_pari(v: &[i32]) -> i32` (il doppio del primo pari, 0 se non c'è) usando `match` o `if let`.

# Codice
```rust
fn primo_pari(v: &[i32]) -> Option<i32> {
    // scrivi qui
    Some(0)
}

fn doppio_del_primo_pari(v: &[i32]) -> i32 {
    // scrivi qui
    -1
}
```

# Test
```rust
eq("trovato", primo_pari(&[3, 8, 4]), Some(8));
eq("nessuno", primo_pari(&[1, 3]), None);
eq("doppio", doppio_del_primo_pari(&[1, 6]), 12);
eq("doppio zero", doppio_del_primo_pari(&[1]), 0);
```

# Suggerimenti
1. `return Some(x);` dentro il ciclo, `None` alla fine.
2. `match primo_pari(v) { Some(x) => x * 2, None => 0 }`

# Soluzione
```rust
fn primo_pari(v: &[i32]) -> Option<i32> {
    for &x in v {
        if x % 2 == 0 {
            return Some(x);
        }
    }
    None
}

fn doppio_del_primo_pari(v: &[i32]) -> i32 {
    match primo_pari(v) {
        Some(x) => x * 2,
        None => 0,
    }
}
```
