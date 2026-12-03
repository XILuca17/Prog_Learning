---
title: "Da testo a numero: parse"
type: code
xp: 25
---

# Spiegazione
`"42".parse::<i32>()` prova a convertire e restituisce un `Result`: `Ok(42)` oppure `Err(...)` se il testo non è un numero. `unwrap_or` dà un valore di riserva:

```rust
"42".parse::<i32>()               // Ok(42)
"ciao".parse::<i32>().unwrap_or(0)  // 0
let n: i32 = "7".parse().unwrap_or(0);
```

# Esempio
```rust
let n: i32 = "12".parse().unwrap_or(0);
println!("{}", n * 2);
```

# Esercizio
Completa `somma_testi(testi: &[&str]) -> i32`: la somma dei testi che sono numeri validi, ignorando gli altri.

# Codice
```rust
fn somma_testi(testi: &[&str]) -> i32 {
    // scrivi qui
    -1
}
```

# Test
```rust
eq("misti", somma_testi(&["3", "ciao", "4", ""]), 7);
eq("negativi", somma_testi(&["-2", "5"]), 3);
```

# Suggerimenti
1. `x.parse::<i32>().unwrap_or(0)`
2. Somma in un ciclo.

# Soluzione
```rust
fn somma_testi(testi: &[&str]) -> i32 {
    let mut t = 0;
    for x in testi {
        t += x.parse::<i32>().unwrap_or(0);
    }
    t
}
```
