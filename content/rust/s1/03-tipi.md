---
title: "Tipi e conversioni: as"
type: code
xp: 25
---

# Spiegazione
I tipi principali: `i32` (interi), `f64` (con la virgola), `bool`, `char`. Rust **non** mescola i tipi da solo: si converte con `as`.

Tra interi `/` è una divisione **intera** e `%` dà il resto. Per farlo controllare dal gioco, scriverai delle **funzioni**:

```rust
fn media(a: i32, b: i32) -> f64 {
    (a + b) as f64 / 2.0
}
```

L'ultima espressione **senza `;`** è il valore restituito.

# Esempio
```rust
println!("{}", 17 / 5);           // 3
println!("{}", 17 % 5);           // 2
println!("{}", 17 as f64 / 5.0);  // 3.4
```

# Esercizio
Completa `minuti_avanzati(totale: i32)` (i minuti che restano tolte le ore piene) e `media(a: i32, b: i32)` (con la virgola).

# Codice
```rust
fn minuti_avanzati(totale: i32) -> i32 {
    // scrivi qui
    -1
}

fn media(a: i32, b: i32) -> f64 {
    // scrivi qui
    0.0
}
```

# Test
```rust
eq("135 minuti", minuti_avanzati(135), 15);
eq("60 minuti", minuti_avanzati(60), 0);
eq("media 3 e 4", media(3, 4), 3.5);
```

# Suggerimenti
1. `totale % 60`
2. `(a + b) as f64 / 2.0`

# Soluzione
```rust
fn minuti_avanzati(totale: i32) -> i32 {
    totale % 60
}

fn media(a: i32, b: i32) -> f64 {
    (a + b) as f64 / 2.0
}
```
