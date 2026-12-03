---
title: "Scegliere tra tanti: match"
type: code
xp: 25
---

# Spiegazione
`match` confronta un valore con dei **modelli** e deve coprirli **tutti** (`_` è "tutto il resto"). Accetta più valori con `|` e intervalli con `..=`:

```rust
let tipo = match giorno {
    6 | 7 => "weekend",
    1 => "lunedì",
    _ => "feriale",
};
let fascia = match eta {
    0..=12 => "bambino",
    _ => "grande",
};
```

# Esempio
```rust
let voto = 7;
let g = match voto {
    9 | 10 => "ottimo",
    6..=8 => "buono",
    _ => "da rifare",
};
println!("{g}");
```

# Esercizio
Completa `valore(rarita: &str) -> i32` con un `match`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.

# Codice
```rust
fn valore(rarita: &str) -> i32 {
    // scrivi qui
    -1
}
```

# Test
```rust
eq("comune", valore("comune"), 1);
eq("raro", valore("raro"), 5);
eq("leggendario", valore("leggendario"), 20);
eq("altro", valore("boh"), 0);
```

# Suggerimenti
1. `match rarita { "comune" => 1, ... }`
2. Più valori con `|`; `_ => 0` per il resto.

# Soluzione
```rust
fn valore(rarita: &str) -> i32 {
    match rarita {
        "comune" => 1,
        "raro" => 5,
        "epico" | "leggendario" => 20,
        _ => 0,
    }
}
```
