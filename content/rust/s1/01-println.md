---
title: "Il primo programma"
type: code
xp: 25
---

# Spiegazione
Un programma Rust parte dalla funzione `main`. Per stampare si usa la **macro** `println!` (il `!` indica una macro); `{}` è il posto dove va un valore:

```rust
fn main() {
    println!("Ciao!");
    println!("3 per 7 fa {}", 3 * 7);
}
```

# Esempio
```rust
fn main() {
    println!("Benvenuto in PixelCode");
}
```

# Esercizio
Stampa due righe: `Ciao, mondo!` e poi `Il risultato è 21` (calcola `3 * 7` nel codice con `{}`).

# Codice
```rust
fn main() {
    // scrivi qui
}
```

# Output atteso
```
Ciao, mondo!
Il risultato è 21
```

# Suggerimenti
1. `println!("Il risultato è {}", 3 * 7);`
2. Ogni istruzione finisce con `;`.

# Soluzione
```rust
fn main() {
    println!("Ciao, mondo!");
    println!("Il risultato è {}", 3 * 7);
}
```
