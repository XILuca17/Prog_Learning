---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene.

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
Scrivi `acronimo(frase: &str) -> String`: le iniziali maiuscole.

# Test 1
```rust
eq("PNG", acronimo("portable network graphics"), "PNG".to_string());
eq("spazi", acronimo("  ciao  mondo "), "CM".to_string());
```

# Suggerimenti 1
1. `for p in frase.split_whitespace()`
2. `p.chars().next()` dà la prima lettera (un `Option`).

# Fase 2
Aggiungi `palindroma(s: &str) -> bool` (ignora spazi e maiuscole).

# Test 2
```rust
eq("Anna", palindroma("Anna"), true);
eq("frase", palindroma("I topi non avevano nipoti"), true);
eq("no", palindroma("pixel"), false);
```

# Suggerimenti 2
1. `s.to_lowercase().replace(" ", "")`
2. Confronta con `p.chars().rev().collect::<String>()`.

# Fase 3
Aggiungi `conta_vocali(s: &str) -> usize` (a, e, i, o, u, ignorando le maiuscole).

# Test 3
```rust
eq("vocali", conta_vocali("PixelCode"), 4);
eq("nessuna", conta_vocali("xyz"), 0);
```

# Suggerimenti 3
1. `for c in s.to_lowercase().chars()`
2. `if "aeiou".contains(c)`

# Suggerimenti
1. `for p in frase.split_whitespace()`
2. `p.chars().next()` dà la prima lettera (un `Option`).

# Soluzione
```rust
fn acronimo(frase: &str) -> String {
    let mut r = String::new();
    for p in frase.split_whitespace() {
        if let Some(c) = p.chars().next() {
            r.push(c.to_ascii_uppercase());
        }
    }
    r
}

fn palindroma(s: &str) -> bool {
    let p = s.to_lowercase().replace(" ", "");
    p == p.chars().rev().collect::<String>()
}

fn conta_vocali(s: &str) -> usize {
    let mut n = 0;
    for c in s.to_lowercase().chars() {
        if "aeiou".contains(c) {
            n += 1;
        }
    }
    n
}
```
