---
title: "Togliere e inserire"
type: code
xp: 25
---

# Spiegazione
```rust
lista.insert(0, x);     // inserisce in testa
lista.remove(0)         // toglie il primo e lo restituisce
lista[1] = y;           // sostituisce
```

# Esempio
```rust
let mut c = vec!["Ada", "Bob"];
c.insert(0, "Zoe");
println!("{:?}", c);
```

# Esercizio
Completa `turno(coda: &mut Vec<String>, nuovo: &str) -> String`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce.

# Codice
```rust
fn turno(coda: &mut Vec<String>, nuovo: &str) -> String {
    // scrivi qui
    String::new()
}
```

# Test
```rust
let mut c = vec!["Ada".to_string(), "Bob".to_string()];
eq("esce il primo", turno(&mut c, "Cid"), "Ada".to_string());
eq("coda", c, vec!["Bob".to_string(), "Cid".to_string()]);
```

# Suggerimenti
1. `coda.push(nuovo.to_string());`
2. `coda.remove(0)` restituisce l'elemento tolto.

# Soluzione
```rust
fn turno(coda: &mut Vec<String>, nuovo: &str) -> String {
    coda.push(nuovo.to_string());
    coda.remove(0)
}
```
