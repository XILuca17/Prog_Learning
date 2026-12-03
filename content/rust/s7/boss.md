---
title: "Boss: il bibliotecario oscuro"
type: boss
xp: 120
---

# Spiegazione
Il bibliotecario archivia tutto in mappe.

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
use std::collections::{BTreeMap, BTreeSet, HashMap};

// scrivi qui le funzioni
```

# Fase 1
Scrivi `per_iniziale(nomi: &[&str]) -> HashMap<char, Vec<String>>` (nell'ordine originale).

# Test 1
```rust
let g = per_iniziale(&["Ada", "Bob", "Alan"]);
eq("A", g[&'A'].clone(), vec!["Ada".to_string(), "Alan".to_string()]);
eq("B", g[&'B'].clone(), vec!["Bob".to_string()]);
```

# Suggerimenti 1
1. `n.chars().next().unwrap()` è l'iniziale.
2. `g.entry(c).or_insert(Vec::new()).push(n.to_string());`

# Fase 2
Aggiungi `piu_frequente(v: &[&str]) -> Option<String>` (a parità, il primo in ordine alfabetico).

# Test 2
```rust
eq("frequente", piu_frequente(&["b", "a", "b", "a", "c"]), Some("a".to_string()));
eq("vuoto", piu_frequente(&[]), None);
```

# Suggerimenti 2
1. Conta in una `BTreeMap` (già ordinata).
2. Aggiorna solo se il conteggio è strettamente maggiore.

# Fase 3
Aggiungi `mancanti(richiesti: &[&str], posseduti: &[&str]) -> Vec<String>`: i richiesti non posseduti, ordinati e senza doppioni.

# Test 3
```rust
eq("mancanti", mancanti(&["mappa", "corda", "torcia", "mappa"], &["corda"]), vec!["mappa".to_string(), "torcia".to_string()]);
```

# Suggerimenti 3
1. Un `BTreeSet` tiene ordine e niente doppioni.
2. Inserisci solo se `!posseduti.contains(x)`.

# Suggerimenti
1. `n.chars().next().unwrap()` è l'iniziale.
2. `g.entry(c).or_insert(Vec::new()).push(n.to_string());`

# Soluzione
```rust
use std::collections::{BTreeMap, BTreeSet, HashMap};

fn per_iniziale(nomi: &[&str]) -> HashMap<char, Vec<String>> {
    let mut g = HashMap::new();
    for n in nomi {
        let c = n.chars().next().unwrap();
        g.entry(c).or_insert(Vec::new()).push(n.to_string());
    }
    g
}

fn piu_frequente(v: &[&str]) -> Option<String> {
    let mut c = BTreeMap::new();
    for x in v {
        *c.entry(*x).or_insert(0) += 1;
    }
    let mut best = None;
    let mut n = 0;
    for (k, conta) in &c {
        if *conta > n {
            best = Some(k.to_string());
            n = *conta;
        }
    }
    best
}

fn mancanti(richiesti: &[&str], posseduti: &[&str]) -> Vec<String> {
    let mut s = BTreeSet::new();
    for x in richiesti {
        if !posseduti.contains(x) {
            s.insert(x.to_string());
        }
    }
    s.into_iter().collect()
}
```
