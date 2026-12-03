---
title: "Vero o falso: bool"
type: code
xp: 25
---

# Spiegazione
I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `bool`: `true` o `false`.

```rust
let vite = 0;
let sconfitto = vite == 0;   // true
```

# Esempio
```rust
println!("{}", 5 > 3);
```

# Esercizio
Completa `sconfitto(vite: i32) -> bool`: vero se le vite sono 0 o meno.

# Codice
```rust
fn sconfitto(vite: i32) -> bool {
    // scrivi qui
    false
}
```

# Test
```rust
eq("0 vite", sconfitto(0), true);
eq("3 vite", sconfitto(3), false);
eq("-1", sconfitto(-1), true);
```

# Suggerimenti
1. `vite <= 0` senza `;`.
2. Il confronto è già un `bool`.

# Soluzione
```rust
fn sconfitto(vite: i32) -> bool {
    vite <= 0
}
```
