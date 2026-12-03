---
title: "break e continue"
type: code
xp: 25
---

# Spiegazione
- `break` esce dal ciclo
- `continue` salta al giro dopo

# Esempio
```rust
for i in 1..=10 {
    if i % 2 == 0 { continue; }
    if i > 7 { break; }
    println!("{i}");
}
```

# Esercizio
Completa `primo_divisore(n: u32) -> u32`: il più piccolo divisore di n maggiore di 1 (per un primo è n). Usa `break`.

# Codice
```rust
fn primo_divisore(n: u32) -> u32 {
    // scrivi qui
    0
}
```

# Test
```rust
eq("91", primo_divisore(91), 7);
eq("primo", primo_divisore(13), 13);
eq("pari", primo_divisore(100), 2);
```

# Suggerimenti
1. Un `let mut d = 2` e un ciclo `while d < n`.
2. Appena `n % d == 0`, `break`.

# Soluzione
```rust
fn primo_divisore(n: u32) -> u32 {
    let mut d = 2;
    while d < n {
        if n % d == 0 {
            break;
        }
        d += 1;
    }
    d
}
```
