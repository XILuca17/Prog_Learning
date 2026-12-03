---
title: "Cercare: contains e position"
type: code
xp: 25
---

# Spiegazione
```rust
zaino.contains(&"spada")                     // true se c'è
voti.iter().position(|&x| x == 9)            // Some(posizione) oppure None
voti.iter().max()                            // Some(&massimo)
```

# Esempio
```rust
let v = vec![3, 9, 2, 9];
println!("{} {:?}", v.contains(&9), v.iter().position(|&x| x == 9));
```

# Esercizio
Completa `ordinate_uniche(parole: &[&str]) -> Vec<String>`: senza doppioni (con `contains`), in ordine alfabetico.

# Codice
```rust
fn ordinate_uniche(parole: &[&str]) -> Vec<String> {
    // scrivi qui
    Vec::new()
}
```

# Test
```rust
eq("uniche", ordinate_uniche(&["mappa", "corda", "mappa", "arco"]), vec!["arco".to_string(), "corda".to_string(), "mappa".to_string()]);
```

# Suggerimenti
1. Aggiungi solo se `!r.contains(&s)`.
2. Alla fine `r.sort()`.

# Soluzione
```rust
fn ordinate_uniche(parole: &[&str]) -> Vec<String> {
    let mut r: Vec<String> = Vec::new();
    for p in parole {
        let s = p.to_string();
        if !r.contains(&s) {
            r.push(s);
        }
    }
    r.sort();
    r
}
```
