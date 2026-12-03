---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per funzioni.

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
Scrivi `in_fahrenheit(c: f64) -> f64` e `in_celsius(f: f64) -> f64`.

# Test 1
```rust
eq("100 C", in_fahrenheit(100.0), 212.0);
eq("212 F", in_celsius(212.0), 100.0);
```

# Suggerimenti 1
1. `c * 9.0 / 5.0 + 32.0`
2. Il contrario: `(f - 32.0) * 5.0 / 9.0`.

# Fase 2
Aggiungi `media(valori: &[f64]) -> f64` (0 se vuota).

# Test 2
```rust
eq("tre", media(&[1.0, 2.0, 6.0]), 3.0);
eq("nessuno", media(&[]), 0.0);
```

# Suggerimenti 2
1. `valori.is_empty()`
2. Dividi per `valori.len() as f64`.

# Fase 3
Aggiungi `mcd(a: u32, b: u32) -> u32` ricorsivo (Euclide).

# Test 3
```rust
eq("12 e 18", mcd(12, 18), 6);
eq("17 e 5", mcd(17, 5), 1);
eq("con 0", mcd(7, 0), 7);
```

# Suggerimenti 3
1. Caso base `b == 0`.
2. `mcd(b, a % b)`

# Suggerimenti
1. `c * 9.0 / 5.0 + 32.0`
2. Il contrario: `(f - 32.0) * 5.0 / 9.0`.

# Soluzione
```rust
fn in_fahrenheit(c: f64) -> f64 {
    c * 9.0 / 5.0 + 32.0
}

fn in_celsius(f: f64) -> f64 {
    (f - 32.0) * 5.0 / 9.0
}

fn media(valori: &[f64]) -> f64 {
    if valori.is_empty() {
        return 0.0;
    }
    let mut s = 0.0;
    for v in valori {
        s += v;
    }
    s / valori.len() as f64
}

fn mcd(a: u32, b: u32) -> u32 {
    if b == 0 { a } else { mcd(b, a % b) }
}
```
