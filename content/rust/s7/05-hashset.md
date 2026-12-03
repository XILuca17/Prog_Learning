---
title: "Insiemi: HashSet"
type: code
xp: 25
---

# Spiegazione
Un `HashSet` non ha doppioni:

```rust
use std::collections::HashSet;

let mut visti = HashSet::new();
visti.insert("a");      // true
visti.insert("a");      // false: c'era già
visti.contains("a")     // true
```

# Esempio
```rust
use std::collections::HashSet;

fn main() {
    let l: HashSet<char> = "mamma".chars().collect();
    println!("{}", l.len());
}
```

# Esercizio
Completa `primo_ripetuto(v: &[&str]) -> Option<String>`: il primo elemento che compare per la seconda volta, oppure `None`.

# Codice
```rust
use std::collections::HashSet;

fn primo_ripetuto(v: &[&str]) -> Option<String> {
    // scrivi qui
    None
}
```

# Test
```rust
eq("ripetuto", primo_ripetuto(&["a", "b", "c", "b", "a"]), Some("b".to_string()));
eq("nessuno", primo_ripetuto(&["x", "y"]), None);
```

# Suggerimenti
1. `visti.insert(*x)` restituisce `false` se c'era già!
2. `Some(x.to_string())` oppure `None`.

# Soluzione
```rust
use std::collections::HashSet;

fn primo_ripetuto(v: &[&str]) -> Option<String> {
    let mut visti = HashSet::new();
    for x in v {
        if !visti.insert(*x) {
            return Some(x.to_string());
        }
    }
    None
}
```
