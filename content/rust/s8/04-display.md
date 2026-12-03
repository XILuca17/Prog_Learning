---
title: "Stampare: il tratto Display"
type: code
xp: 25
---

# Spiegazione
Per poter stampare un tuo tipo con `{}` si implementa il **tratto** `Display`:

```rust
use std::fmt;

impl fmt::Display for Oro {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{} oro", self.n)
    }
}
println!("{}", Oro { n: 5 });   // 5 oro
```

Così funziona anche `.to_string()`.

# Esempio
```rust
use std::fmt;

struct Gemma { colore: String }

impl fmt::Display for Gemma {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "gemma {}", self.colore)
    }
}
```

# Esercizio
Crea la `struct Mostro` (`nome: String`, `livello: i32`) e implementa `Display` in modo che stampi ad esempio `Slime (lv 3)`.

# Codice
```rust
use std::fmt;

// scrivi qui la struct Mostro e Display
```

# Test
```rust
let m = Mostro { nome: "Slime".to_string(), livello: 3 };
eq("to_string", m.to_string(), "Slime (lv 3)".to_string());
eq("format", format!("{}", Mostro { nome: "Topo".to_string(), livello: 1 }), "Topo (lv 1)".to_string());
```

# Suggerimenti
1. `impl fmt::Display for Mostro { fn fmt(...) ... }`
2. `write!(f, "{} (lv {})", self.nome, self.livello)`

# Soluzione
```rust
use std::fmt;

struct Mostro {
    nome: String,
    livello: i32,
}

impl fmt::Display for Mostro {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{} (lv {})", self.nome, self.livello)
    }
}
```
