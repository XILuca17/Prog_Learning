---
title: "Closure"
type: code
xp: 25
---

# Spiegazione
Una **closure** è una funzione scritta al volo tra `| |`; può usare le variabili intorno:

```rust
let doppio = |x: i32| x * 2;
doppio(5)    // 10
let k = 3;
let per_k = |x: i32| x * k;    // usa k

fn applica(n: i32, f: impl Fn(i32) -> i32) -> i32 { f(n) }
applica(4, |x| x + 1)          // 5
```

# Esempio
```rust
let quadrato = |x: i32| x * x;
println!("{}", quadrato(9));
```

# Esercizio
Scrivi `moltiplicatore(k: i32) -> impl Fn(i32) -> i32` che restituisce una closure (serve `move`) e `applica_n_volte(x: i32, n: u32, f: impl Fn(i32) -> i32) -> i32`.

# Codice
```rust
// scrivi qui le funzioni
```

# Test
```rust
eq("triplo", moltiplicatore(3)(5), 15);
eq("tre volte +2", applica_n_volte(1, 3, |x| x + 2), 7);
eq("raddoppi", applica_n_volte(1, 10, moltiplicatore(2)), 1024);
```

# Suggerimenti
1. `move |x| x * k` porta `k` dentro la closure.
2. `for _ in 0..n { r = f(r); }`

# Soluzione
```rust
fn moltiplicatore(k: i32) -> impl Fn(i32) -> i32 {
    move |x| x * k
}

fn applica_n_volte(x: i32, n: u32, f: impl Fn(i32) -> i32) -> i32 {
    let mut r = x;
    for _ in 0..n {
        r = f(r);
    }
    r
}
```
