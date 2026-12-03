---
title: "Costanti: const"
type: code
xp: 25
---

# Spiegazione
Le costanti si scrivono con `const`, il nome in MAIUSCOLO e il tipo **obbligatorio**:

```rust
const VITA_MASSIMA: i32 = 100;
```

# Esempio
```rust
const PI_GRECO: f64 = 3.14159;

fn main() {
    println!("{}", 2.0 * PI_GRECO);
}
```

# Esercizio
Dichiara `const SECONDI_ORA: i32 = 3600;` e completa `secondi(ore: i32, minuti: i32)` usandola.

# Codice
```rust
fn secondi(ore: i32, minuti: i32) -> i32 {
    // scrivi qui
    0
}
```

# Test
```rust
eq("costante", SECONDI_ORA, 3600);
eq("1h30", secondi(1, 30), 5400);
eq("0h1", secondi(0, 1), 60);
```

# Suggerimenti
1. `const SECONDI_ORA: i32 = 3600;` fuori dalla funzione.
2. Un minuto sono 60 secondi.

# Soluzione
```rust
const SECONDI_ORA: i32 = 3600;

fn secondi(ore: i32, minuti: i32) -> i32 {
    ore * SECONDI_ORA + minuti * 60
}
```
