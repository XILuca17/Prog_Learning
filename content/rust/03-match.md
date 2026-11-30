---
title: match
type: fill
xp: 25
---

# Spiegazione
`match` confronta un valore con dei **modelli** e deve coprirli **tutti** (il compilatore controlla!):

```rust
let descrizione = match n {
    0 => "zero",
    1 | 2 | 3 => "pochi",         // più valori
    4..=9 => "parecchi",          // intervallo incluso
    _ => "tanti",                 // tutto il resto
};
```

Come `if`, anche `match` è un'**espressione** che restituisce un valore.

# Esempio
```rust
fn giorno(n: u8) -> &'static str {
    match n {
        6 | 7 => "weekend",
        1..=5 => "lavoro",
        _ => "?",
    }
}
```

# Esercizio
Completa `semaforo(colore)`: restituisce cosa fare in base al colore (`"verde"` → `"vai"`, `"giallo"` → `"rallenta"`, `"rosso"` → `"fermati"`, qualsiasi altro → `"guasto"`).

# Codice
```rust
fn semaforo(colore: &str) -> &str {
    ___ colore {
        "verde" ___ "vai",
        "giallo" => "rallenta",
        "rosso" => "fermati",
        ___ => "guasto",
    }
}
```

# Test
```rust
eq("verde", semaforo("verde"), "vai");
eq("giallo", semaforo("giallo"), "rallenta");
eq("rosso", semaforo("rosso"), "fermati");
eq("blu", semaforo("blu"), "guasto");
```

# Suggerimenti
1. La parola chiave è `match`.
2. Ogni ramo usa la freccia `=>`.
3. Il caso "tutto il resto" si scrive con il trattino basso `_`.

# Soluzione
```rust
fn semaforo(colore: &str) -> &str {
    match colore {
        "verde" => "vai",
        "giallo" => "rallenta",
        "rosso" => "fermati",
        _ => "guasto",
    }
}
```
