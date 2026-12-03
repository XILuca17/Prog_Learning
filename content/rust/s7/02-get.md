---
title: "Chiavi che mancano: get"
type: code
xp: 25
---

# Spiegazione
`mappa["chiave"]` **va in errore** se la chiave non c'è. `get` invece restituisce un `Option`: `Some(&valore)` oppure `None`.

```rust
match prezzi.get("scudo") {
    Some(p) => println!("costa {p}"),
    None => println!("non c'è"),
}
prezzi.get("scudo").copied().unwrap_or(0)   // 0 se manca
```

# Esempio
```rust
use std::collections::HashMap;

fn main() {
    let p = HashMap::from([("mela", 1)]);
    println!("{:?} {:?}", p.get("mela"), p.get("pera"));
}
```

# Esercizio
Completa `prezzo(listino: &HashMap<&str, i32>, oggetto: &str) -> i32`: il prezzo oppure -1.

# Codice
```rust
use std::collections::HashMap;

fn prezzo(listino: &HashMap<&str, i32>, oggetto: &str) -> i32 {
    // scrivi qui
    listino[oggetto]
}
```

# Test
```rust
let l = HashMap::from([("spada", 50), ("sasso", 0)]);
eq("presente", prezzo(&l, "spada"), 50);
eq("gratis", prezzo(&l, "sasso"), 0);
eq("assente", prezzo(&l, "arco"), -1);
```

# Suggerimenti
1. `match listino.get(oggetto) { Some(p) => *p, None => -1 }`
2. Oppure `.copied().unwrap_or(-1)`.

# Soluzione
```rust
use std::collections::HashMap;

fn prezzo(listino: &HashMap<&str, i32>, oggetto: &str) -> i32 {
    match listino.get(oggetto) {
        Some(p) => *p,
        None => -1,
    }
}
```
