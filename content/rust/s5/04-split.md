---
title: "Spezzare e unire"
type: code
xp: 25
---

# Spiegazione
- `s.split_whitespace()` spezza sugli spazi (anche doppi)
- `s.split(',')` spezza su un carattere
- `.collect::<Vec<&str>>()` raccoglie i pezzi in un vettore
- `pezzi.join("-")` li unisce

```rust
let p: Vec<&str> = "a b  c".split_whitespace().collect();
p.join("/")   // "a/b/c"
```

# Esempio
```rust
let p: Vec<&str> = "rosso verde blu".split_whitespace().collect();
println!("{} {}", p.len(), p.join("+"));
```

# Esercizio
Completa `slug(titolo: &str) -> String`: minuscolo e parole unite da trattini (`"  Il Drago  Rosso "` → `"il-drago-rosso"`).

# Codice
```rust
fn slug(titolo: &str) -> String {
    // scrivi qui
    String::new()
}
```

# Test
```rust
eq("titolo", slug("  Il Drago  Rosso "), "il-drago-rosso".to_string());
eq("una parola", slug("Pixel"), "pixel".to_string());
```

# Suggerimenti
1. Salva prima `to_lowercase()` in una variabile.
2. `split_whitespace().collect()` e poi `join("-")`.

# Soluzione
```rust
fn slug(titolo: &str) -> String {
    let minuscolo = titolo.to_lowercase();
    let parole: Vec<&str> = minuscolo.split_whitespace().collect();
    parole.join("-")
}
```
