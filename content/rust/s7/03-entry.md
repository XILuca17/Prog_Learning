---
title: "Contare con entry"
type: code
xp: 25
---

# Spiegazione
`entry(chiave).or_insert(0)` restituisce il valore (creandolo a 0 se manca) e permette di modificarlo:

```rust
let mut c = HashMap::new();
for p in parole {
    *c.entry(p).or_insert(0) += 1;
}
```

# Esempio
```rust
use std::collections::HashMap;

fn main() {
    let mut c = HashMap::new();
    for l in "mamma".chars() {
        *c.entry(l).or_insert(0) += 1;
    }
    println!("{}", c[&'m']);
}
```

# Esercizio
Completa `conta_parole(frase: &str) -> HashMap<String, i32>`: parola (minuscola) → quante volte compare.

# Codice
```rust
use std::collections::HashMap;

fn conta_parole(frase: &str) -> HashMap<String, i32> {
    // scrivi qui
    HashMap::new()
}
```

# Test
```rust
let c = conta_parole("Il gatto e il topo");
eq("il", c["il"], 2);
eq("gatto", c["gatto"], 1);
eq("parole diverse", c.len(), 4);
```

# Suggerimenti
1. `for p in frase.to_lowercase().split_whitespace()`
2. `*c.entry(p.to_string()).or_insert(0) += 1;`

# Soluzione
```rust
use std::collections::HashMap;

fn conta_parole(frase: &str) -> HashMap<String, i32> {
    let mut c = HashMap::new();
    for p in frase.to_lowercase().split_whitespace() {
        *c.entry(p.to_string()).or_insert(0) += 1;
    }
    c
}
```
