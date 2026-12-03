---
title: "Le lettere: chars"
type: code
xp: 25
---

# Spiegazione
Le stringhe non si leggono con `s[0]`: si scorrono con `.chars()`, che dà i caratteri uno a uno:

```rust
for c in "R2D2".chars() {
    if c.is_ascii_digit() { ... }
}
"pixel".chars().count()        // 5
"pixel".chars().rev().collect::<String>()   // "lexip"
c.to_digit(10)                 // Some(2) per '2'
```

# Esempio
```rust
let mut lettere = 0;
for c in "Ciao 42".chars() {
    if c.is_alphabetic() {
        lettere += 1;
    }
}
println!("{lettere}");
```

# Esercizio
Completa `somma_cifre(s: &str) -> u32`: la somma di tutte le cifre presenti nel testo (`"R2-D2"` → 4).

# Codice
```rust
fn somma_cifre(s: &str) -> u32 {
    // scrivi qui
    1
}
```

# Test
```rust
eq("R2-D2", somma_cifre("R2-D2"), 4);
eq("data", somma_cifre("3/12"), 6);
eq("nessuna", somma_cifre("ciao"), 0);
```

# Suggerimenti
1. `for c in s.chars()`
2. `if let Some(v) = c.to_digit(10) { t += v; }`

# Soluzione
```rust
fn somma_cifre(s: &str) -> u32 {
    let mut t = 0;
    for c in s.chars() {
        if let Some(v) = c.to_digit(10) {
            t += v;
        }
    }
    t
}
```
