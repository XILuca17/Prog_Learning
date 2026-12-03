---
title: "Combinare condizioni"
type: code
xp: 25
---

# Spiegazione
`&&` (e), `||` (o), `!` (non):

```rust
if eta >= 12 && biglietto { ... }
if !piove { ... }
```

# Esempio
```rust
let pioggia = false;
println!("{}", !pioggia);
```

# Esercizio
Completa `puo_entrare(eta: i32, biglietto: bool) -> bool`: vero se l'età è almeno 12 **e** c'è il biglietto, oppure se l'età è almeno 65.

# Codice
```rust
fn puo_entrare(eta: i32, biglietto: bool) -> bool {
    // scrivi qui
    false
}
```

# Test
```rust
eq("ragazzo con biglietto", puo_entrare(14, true), true);
eq("ragazzo senza", puo_entrare(14, false), false);
eq("bambino", puo_entrare(8, true), false);
eq("anziano", puo_entrare(70, false), true);
```

# Suggerimenti
1. Due casi uniti da `||`.
2. Restituisci direttamente l'espressione.

# Soluzione
```rust
fn puo_entrare(eta: i32, biglietto: bool) -> bool {
    (eta >= 12 && biglietto) || eta >= 65
}
```
