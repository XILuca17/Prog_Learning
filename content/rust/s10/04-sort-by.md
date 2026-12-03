---
title: "Ordinare a modo tuo"
type: code
xp: 25
---

# Spiegazione
```rust
parole.sort_by_key(|p| p.len());              // per lunghezza
punti.sort_by(|a, b| b.cmp(a));               // decrescente
parole.sort_by(|a, b| a.len().cmp(&b.len()).then(a.cmp(b)));
```

`cmp` confronta due valori; `then` decide in caso di parità.

# Esempio
```rust
let mut v = vec!["orco", "re", "drago"];
v.sort_by_key(|p| p.len());
println!("{:?}", v);
```

# Esercizio
Completa `per_lunghezza(v: &[&str]) -> Vec<String>`: ordinate per lunghezza e, a parità, alfabetiche.

# Codice
```rust
fn per_lunghezza(v: &[&str]) -> Vec<String> {
    // scrivi qui
    Vec::new()
}
```

# Test
```rust
eq("ordinate", per_lunghezza(&["orco", "re", "elfo", "su"]), vec!["re".to_string(), "su".to_string(), "elfo".to_string(), "orco".to_string()]);
```

# Suggerimenti
1. Prima copia in un `Vec<String>`.
2. `sort_by(|a, b| a.len().cmp(&b.len()).then(a.cmp(b)))`

# Soluzione
```rust
fn per_lunghezza(v: &[&str]) -> Vec<String> {
    let mut r: Vec<String> = v.iter().map(|s| s.to_string()).collect();
    r.sort_by(|a, b| a.len().cmp(&b.len()).then(a.cmp(b)));
    r
}
```
