---
title: "Dizionari: HashMap"
type: code
xp: 25
---

# Spiegazione
Una `HashMap` associa chiavi e valori. Va importata con `use`:

```rust
use std::collections::HashMap;

let mut prezzi = HashMap::new();
prezzi.insert("spada", 50);
prezzi.insert("arco", 30);
prezzi.len()                // 2
prezzi.contains_key("arco") // true
prezzi.remove("arco");
```

# Esempio
```rust
use std::collections::HashMap;

fn main() {
    let mut c = HashMap::new();
    c.insert("Italia", "Roma");
    println!("{}", c["Italia"]);
}
```

# Esercizio
Completa `drago() -> HashMap<String, i32>`: `"vita"` → 100 e `"forza"` → 12, porta la vita a 70, aggiungi `"livello"` → 5.

# Codice
```rust
use std::collections::HashMap;

fn drago() -> HashMap<String, i32> {
    // scrivi qui
    HashMap::new()
}
```

# Test
```rust
let d = drago();
eq("vita", d["vita"], 70);
eq("forza", d["forza"], 12);
eq("livello", d["livello"], 5);
eq("chiavi", d.len(), 3);
```

# Suggerimenti
1. `insert` aggiunge o sostituisce.
2. Le chiavi sono `String`: usa `"vita".to_string()`.

# Soluzione
```rust
use std::collections::HashMap;

fn drago() -> HashMap<String, i32> {
    let mut d = HashMap::new();
    d.insert("vita".to_string(), 100);
    d.insert("forza".to_string(), 12);
    d.insert("vita".to_string(), 70);
    d.insert("livello".to_string(), 5);
    d
}
```
