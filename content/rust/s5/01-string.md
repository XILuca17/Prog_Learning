---
title: "String e &str"
type: code
xp: 25
---

# Spiegazione
Rust ha due tipi di testo:

- `&str`: un testo **in prestito** (come `"ciao"` scritto nel codice)
- `String`: un testo **posseduto**, che può crescere

```rust
let s: &str = "pixel";
let mut t = String::from("Ciao");
t.push_str(", mondo");
t.push('!');
s.len()                // 5
s.to_uppercase()       // "PIXEL" (una String)
```

# Esempio
```rust
let mut s = String::from("drago");
s.push_str(" rosso");
println!("{} {}", s, s.len());
```

# Esercizio
Completa `saluto(nome: &str) -> String`: `"Ciao, NOME!"` con il nome in maiuscolo, costruendo una `String` con `push_str` e `push`.

# Codice
```rust
fn saluto(nome: &str) -> String {
    // scrivi qui
    String::new()
}
```

# Test
```rust
eq("Ada", saluto("Ada"), "Ciao, ADA!".to_string());
eq("bob", saluto("bob"), "Ciao, BOB!".to_string());
```

# Suggerimenti
1. `String::from("Ciao, ")`
2. `s.push_str(&nome.to_uppercase()); s.push('!');`

# Soluzione
```rust
fn saluto(nome: &str) -> String {
    let mut s = String::from("Ciao, ");
    s.push_str(&nome.to_uppercase());
    s.push('!');
    s
}
```
