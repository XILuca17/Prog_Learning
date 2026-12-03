---
title: "Cercare e sostituire"
type: code
xp: 25
---

# Spiegazione
```rust
"banana".contains("nan")          // true
"banana".starts_with("ba")        // true
"banana".find("na")               // Some(2), oppure None
"banana".replace("a", "o")        // "bonono"
"  re ".trim()                    // "re"
"Ciao".to_lowercase()
```

# Esempio
```rust
let f = "il drago rosso";
println!("{} {:?}", f.contains("drago"), f.find("rosso"));
```

# Esercizio
Completa `stessa_parola(a: &str, b: &str) -> bool` (uguali ignorando maiuscole e spazi ai lati) e `censura(frase: &str, parola: &str) -> String` (ogni occorrenza diventa tanti `*`).

# Codice
```rust
fn stessa_parola(a: &str, b: &str) -> bool {
    // scrivi qui
    a == b
}

fn censura(frase: &str, parola: &str) -> String {
    // scrivi qui
    frase.to_string()
}
```

# Test
```rust
eq("maiuscole", stessa_parola("Drago", "DRAGO"), true);
eq("spazi", stessa_parola("  elfo ", "Elfo"), true);
eq("diverse", stessa_parola("orco", "orchi"), false);
eq("censura", censura("un bug e un altro bug", "bug"), "un *** e un altro ***".to_string());
```

# Suggerimenti
1. `trim()` e `to_lowercase()` su entrambe.
2. `frase.replace(parola, &"*".repeat(parola.len()))`

# Soluzione
```rust
fn stessa_parola(a: &str, b: &str) -> bool {
    a.trim().to_lowercase() == b.trim().to_lowercase()
}

fn censura(frase: &str, parola: &str) -> String {
    frase.replace(parola, &"*".repeat(parola.len()))
}
```
