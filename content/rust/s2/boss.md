---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi rispetta le regole.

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
// scrivi qui le funzioni
```

# Fase 1
Scrivi `pedaggio(eta: i32) -> i32` con un `match` e gli intervalli: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.

# Test 1
```rust
eq("bambino", pedaggio(6), 0);
eq("adulto", pedaggio(30), 5);
eq("10 anni", pedaggio(10), 5);
eq("anziano", pedaggio(70), 2);
```

# Suggerimenti 1
1. `0..=9 => 0,`
2. `65.. => 2,`

# Fase 2
Aggiungi `puo_passare(eta: i32, monete: i32) -> bool`.

# Test 2
```rust
eq("bastano", puo_passare(30, 5), true);
eq("non bastano", puo_passare(30, 4), false);
```

# Suggerimenti 2
1. `monete >= pedaggio(eta)`
2. Riusa `pedaggio`.

# Fase 3
Aggiungi `messaggio(eta: i32, monete: i32) -> String`: `"Passa pure"` oppure `"Ti mancano N monete"`.

# Test 3
```rust
eq("passa", messaggio(30, 9), "Passa pure".to_string());
eq("mancano", messaggio(30, 2), "Ti mancano 3 monete".to_string());
```

# Suggerimenti 3
1. Un `if` come espressione.
2. `"Passa pure".to_string()` e `format!(...)`.

# Suggerimenti
1. `0..=9 => 0,`
2. `65.. => 2,`

# Soluzione
```rust
fn pedaggio(eta: i32) -> i32 {
    match eta {
        i32::MIN..=9 => 0,
        65.. => 2,
        _ => 5,
    }
}

fn puo_passare(eta: i32, monete: i32) -> bool {
    monete >= pedaggio(eta)
}

fn messaggio(eta: i32, monete: i32) -> String {
    if puo_passare(eta, monete) {
        "Passa pure".to_string()
    } else {
        format!("Ti mancano {} monete", pedaggio(eta) - monete)
    }
}
```
