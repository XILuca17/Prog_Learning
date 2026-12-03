---
title: "Variabili: let e mut"
type: code
xp: 25
---

# Spiegazione
In Rust le variabili create con `let` **non possono cambiare**. Per poterle modificare serve `mut`:

```rust
let nome = "Ada";
let mut vite = 3;
vite -= 1;
```

Dentro `{}` si può scrivere direttamente il nome di una variabile: `println!("{vite}")`.

# Esempio
```rust
let mut oro = 50;
oro += 10;
println!("Oro: {oro}");
```

# Esercizio
Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.

# Codice
```rust
fn main() {
    // scrivi qui
}
```

# Output atteso
```
Monete: 70
```

# Suggerimenti
1. Serve `let mut`, perché cambia.
2. `println!("Monete: {monete}");`

# Soluzione
```rust
fn main() {
    let mut monete = 20;
    monete += 15;
    monete *= 2;
    println!("Monete: {monete}");
}
```
