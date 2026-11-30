---
title: "Boss: il magazzino del granchio"
type: boss
xp: 100
---

# Spiegazione
Ferris il granchio gestisce un magazzino e vuole un programma **senza bug di memoria**. Userai `struct`, `impl`, `HashMap`, `Option` e `Result`.

- `Option<T>`: `Some(valore)` oppure `None`
- `Result<T, E>`: `Ok(valore)` oppure `Err(errore)` — Rust ti obbliga a gestire gli errori!

```rust
use std::collections::HashMap;
let mut scorte: HashMap<String, u32> = HashMap::new();
*scorte.entry("viti".to_string()).or_insert(0) += 10;
```

# Esempio
```rust
fn dividi(a: i32, b: i32) -> Result<i32, String> {
    if b == 0 { return Err("divisione per zero".to_string()); }
    Ok(a / b)
}
```

# Esercizio
Implementa per `Magazzino`:

1. `fn carica(&mut self, articolo: &str, quantita: u32)` → aggiunge alla scorta
2. `fn preleva(&mut self, articolo: &str, quantita: u32) -> Result<u32, String>` → toglie e restituisce `Ok(rimanenza)`; se l'articolo non c'è restituisce `Err("articolo sconosciuto")`, se non basta `Err("scorta insufficiente")` (senza togliere nulla)
3. `fn quantita(&self, articolo: &str) -> Option<u32>`
4. `fn esauriti(&self) -> Vec<String>` → gli articoli con scorta 0, in ordine alfabetico

# Codice
```rust
use std::collections::HashMap;

struct Magazzino {
    scorte: HashMap<String, u32>,
}

impl Magazzino {
    fn nuovo() -> Magazzino {
        Magazzino { scorte: HashMap::new() }
    }
}
```

# Test
```rust
let mut m = Magazzino::nuovo();
m.carica("viti", 10);
m.carica("bulloni", 3);
m.carica("viti", 5);
eq("viti", m.quantita("viti"), Some(15));
eq("chiodi", m.quantita("chiodi"), None);
eq("preleva ok", m.preleva("viti", 4), Ok(11));
eq("troppi", m.preleva("bulloni", 9), Err("scorta insufficiente".to_string()));
eq("bulloni intatti", m.quantita("bulloni"), Some(3));
eq("sconosciuto", m.preleva("razzi", 1), Err("articolo sconosciuto".to_string()));
eq("finiti", m.preleva("bulloni", 3), Ok(0));
m.carica("dadi", 0);
eq("esauriti", m.esauriti(), vec!["bulloni".to_string(), "dadi".to_string()]);
```

# Suggerimenti
1. `carica`: `*self.scorte.entry(articolo.to_string()).or_insert(0) += quantita;`
2. In `preleva` usa `match self.scorte.get_mut(articolo)`: con `None` restituisci l'errore, con `Some(q)` controlla se `*q < quantita`.
3. `quantita` = `self.scorte.get(articolo).copied()`. Per `esauriti` filtra, raccogli in un `Vec<String>` e chiama `sort()`.

# Soluzione
```rust
use std::collections::HashMap;

struct Magazzino {
    scorte: HashMap<String, u32>,
}

impl Magazzino {
    fn nuovo() -> Magazzino {
        Magazzino { scorte: HashMap::new() }
    }

    fn carica(&mut self, articolo: &str, quantita: u32) {
        *self.scorte.entry(articolo.to_string()).or_insert(0) += quantita;
    }

    fn preleva(&mut self, articolo: &str, quantita: u32) -> Result<u32, String> {
        match self.scorte.get_mut(articolo) {
            None => Err("articolo sconosciuto".to_string()),
            Some(q) => {
                if *q < quantita {
                    return Err("scorta insufficiente".to_string());
                }
                *q -= quantita;
                Ok(*q)
            }
        }
    }

    fn quantita(&self, articolo: &str) -> Option<u32> {
        self.scorte.get(articolo).copied()
    }

    fn esauriti(&self) -> Vec<String> {
        let mut v: Vec<String> = self.scorte.iter().filter(|(_, q)| **q == 0).map(|(a, _)| a.clone()).collect();
        v.sort();
        v
    }
}
```
