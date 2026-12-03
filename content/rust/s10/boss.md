---
title: "Boss: il Re di Rust"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss usa iteratori, closure e Option.

# Esempio
```rust
fn main() {
    // scrivi qui
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```rust
// scrivi qui la struct Giocatore e le funzioni
```

# Fase 1
Crea la struct `Giocatore { nome: String, punti: i32 }` con `#[derive(Clone)]` e la funzione `classifica(v: &[Giocatore]) -> Vec<String>`: i nomi per punti decrescenti (a parità, alfabetico).

# Test 1
```rust
let g = |n: &str, p: i32| Giocatore { nome: n.to_string(), punti: p };
eq("classifica", classifica(&[g("Bob", 5), g("Zoe", 9), g("Ada", 9)]), vec!["Ada".to_string(), "Zoe".to_string(), "Bob".to_string()]);
```

# Suggerimenti 1
1. Copia con `v.to_vec()` e ordina con `sort_by`.
2. `b.punti.cmp(&a.punti).then(a.nome.cmp(&b.nome))`

# Fase 2
Aggiungi `media(v: &[Giocatore]) -> Option<f64>`: `None` se vuoto.

# Test 2
```rust
let g = |n: &str, p: i32| Giocatore { nome: n.to_string(), punti: p };
eq("media", media(&[g("a", 4), g("b", 6)]), Some(5.0));
eq("vuoto", media(&[]), None);
```

# Suggerimenti 2
1. `if v.is_empty() { return None; }`
2. Somma con `iter().map(|g| g.punti).sum::<i32>()`.

# Fase 3
Aggiungi `promossi(v: &[Giocatore], soglia: i32) -> (Vec<String>, Vec<String>)`: con `partition`, i nomi di chi ha almeno la soglia e quelli degli altri.

# Test 3
```rust
let g = |n: &str, p: i32| Giocatore { nome: n.to_string(), punti: p };
let (si, no) = promossi(&[g("Ada", 9), g("Bob", 3), g("Cid", 6)], 6);
eq("promossi", si, vec!["Ada".to_string(), "Cid".to_string()]);
eq("bocciati", no, vec!["Bob".to_string()]);
```

# Suggerimenti 3
1. `let (a, b): (Vec<&Giocatore>, Vec<&Giocatore>) = v.iter().partition(|g| g.punti >= soglia);`
2. Poi trasforma in nomi con `map` e `collect`.

# Suggerimenti
1. Copia con `v.to_vec()` e ordina con `sort_by`.
2. `b.punti.cmp(&a.punti).then(a.nome.cmp(&b.nome))`

# Soluzione
```rust
#[derive(Clone)]
struct Giocatore {
    nome: String,
    punti: i32,
}

fn classifica(v: &[Giocatore]) -> Vec<String> {
    let mut c = v.to_vec();
    c.sort_by(|a, b| b.punti.cmp(&a.punti).then(a.nome.cmp(&b.nome)));
    c.into_iter().map(|g| g.nome).collect()
}

fn media(v: &[Giocatore]) -> Option<f64> {
    if v.is_empty() {
        return None;
    }
    let s: i32 = v.iter().map(|g| g.punti).sum();
    Some(s as f64 / v.len() as f64)
}

fn promossi(v: &[Giocatore], soglia: i32) -> (Vec<String>, Vec<String>) {
    let (a, b): (Vec<&Giocatore>, Vec<&Giocatore>) = v.iter().partition(|g| g.punti >= soglia);
    (a.iter().map(|g| g.nome.clone()).collect(), b.iter().map(|g| g.nome.clone()).collect())
}
```
