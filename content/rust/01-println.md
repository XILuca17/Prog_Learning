---
title: fn main e println!
type: code
xp: 20
---

# Spiegazione
Un programma Rust parte da `fn main()`:

```rust
fn main() {
    println!("Ciao!");
}
```

- `println!` ha un punto esclamativo perché è una **macro**, non una funzione
- le graffe `{}` dentro la stringa sono **segnaposto**: `println!("Ho {} anni", 9)`
- puoi anche scrivere il nome della variabile dentro: `println!("Ho {anni} anni")`
- ogni istruzione finisce con `;`

# Esempio
```rust
fn main() {
    let granchio = "Ferris";
    println!("Ciao, sono {}!", granchio);
    println!("{granchio} ha {} zampe", 10);
}
```

# Esercizio
Stampa queste due righe, calcolando 2 elevato alla 10 come `2_i32.pow(10)` (oppure 1024 scritto a mano):

```output
Rust è pronto
1 KB = 1024 byte
```

# Codice
```rust
fn main() {
    // scrivi qui
}
```

# Output atteso
```
Rust è pronto
1 KB = 1024 byte
```

# Suggerimenti
1. `println!("Rust è pronto");`
2. `println!("1 KB = {} byte", 2_i32.pow(10));`

# Soluzione
```rust
fn main() {
    println!("Rust è pronto");
    println!("1 KB = {} byte", 2_i32.pow(10));
}
```
