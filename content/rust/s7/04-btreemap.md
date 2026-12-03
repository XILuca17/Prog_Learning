---
title: "Mappe ordinate: BTreeMap"
type: code
xp: 25
---

# Spiegazione
Una `HashMap` non ha un ordine preciso. Una `BTreeMap` tiene le chiavi **ordinate**. Si scorrono entrambe con `for (chiave, valore) in &mappa`:

```rust
use std::collections::BTreeMap;

let voti = BTreeMap::from([("Zoe", 7), ("Ada", 9)]);
for (nome, voto) in &voti {
    println!("{nome}: {voto}");   // Ada prima di Zoe
}
```

# Esempio
```rust
use std::collections::BTreeMap;

fn main() {
    let m = BTreeMap::from([("b", 2), ("a", 1)]);
    println!("{:?}", m);
}
```

# Esercizio
Completa `promossi(voti: &HashMap<&str, i32>) -> Vec<String>`: i nomi con voto almeno 6, in ordine alfabetico (copia la mappa in una `BTreeMap`).

# Codice
```rust
use std::collections::{BTreeMap, HashMap};

fn promossi(voti: &HashMap<&str, i32>) -> Vec<String> {
    // scrivi qui
    Vec::new()
}
```

# Test
```rust
let v = HashMap::from([("Zoe", 7), ("Bob", 5), ("Ada", 6), ("Cid", 10)]);
eq("promossi", promossi(&v), vec!["Ada".to_string(), "Cid".to_string(), "Zoe".to_string()]);
```

# Suggerimenti
1. `voti.iter().map(|(k, v)| (*k, *v)).collect()` in una `BTreeMap`.
2. Poi scorrila: le chiavi sono già in ordine.

# Soluzione
```rust
use std::collections::{BTreeMap, HashMap};

fn promossi(voti: &HashMap<&str, i32>) -> Vec<String> {
    let ordinati: BTreeMap<&str, i32> = voti.iter().map(|(k, v)| (*k, *v)).collect();
    let mut r = Vec::new();
    for (nome, voto) in &ordinati {
        if *voto >= 6 {
            r.push(nome.to_string());
        }
    }
    r
}
```
