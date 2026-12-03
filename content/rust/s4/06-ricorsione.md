---
title: "Ricorsione"
type: code
xp: 25
---

# Spiegazione
Una funzione **ricorsiva** chiama sé stessa su un problema più piccolo, fino a un caso base:

```rust
fn fattoriale(n: u64) -> u64 {
    if n <= 1 { 1 } else { n * fattoriale(n - 1) }
}
```

# Esempio
```rust
fn somma(n: u32) -> u32 {
    if n == 0 { 0 } else { n + somma(n - 1) }
}
```

# Esercizio
Scrivi in modo ricorsivo `potenza(b: i64, e: u32) -> i64` e `fib(n: u32) -> u32`.

# Codice
```rust
fn potenza(b: i64, e: u32) -> i64 {
    // scrivi qui
    0
}

fn fib(n: u32) -> u32 {
    // scrivi qui
    1
}
```

# Test
```rust
eq("2^10", potenza(2, 10), 1024);
eq("3^0", potenza(3, 0), 1);
eq("fib 10", fib(10), 55);
eq("fib 0", fib(0), 0);
```

# Suggerimenti
1. `potenza`: caso base `e == 0`.
2. `fib`: casi base `n < 2`.

# Soluzione
```rust
fn potenza(b: i64, e: u32) -> i64 {
    if e == 0 {
        1
    } else {
        b * potenza(b, e - 1)
    }
}

fn fib(n: u32) -> u32 {
    if n < 2 {
        n
    } else {
        fib(n - 1) + fib(n - 2)
    }
}
```
