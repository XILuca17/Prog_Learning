---
title: "Creare testo: format!"
type: code
xp: 25
---

# Spiegazione
`format!` funziona come `println!` ma **restituisce** una `String` invece di stamparla. `{:.2}` scrive due decimali:

```rust
let nome = "Ada";
let lv = 7;
format!("{nome} lv{lv}")     // "Ada lv7"
format!("{:.2}", 2.5)        // "2.50"
```

# Esempio
```rust
let s = format!("{} ha {} anni", "Luna", 12);
println!("{s}");
```

# Esercizio
Completa `scheda(nome: &str, livello: i32, oro: f64) -> String` → ad esempio `"Luna lv4 - 12.50 oro"`.

# Codice
```rust
fn scheda(nome: &str, livello: i32, oro: f64) -> String {
    // scrivi qui
    String::new()
}
```

# Test
```rust
eq("Luna", scheda("Luna", 4, 12.5), "Luna lv4 - 12.50 oro".to_string());
eq("Bob", scheda("Bob", 10, 3.0), "Bob lv10 - 3.00 oro".to_string());
```

# Suggerimenti
1. `format!("{nome} lv{livello} - {oro:.2} oro")`
2. Niente `;` alla fine: è il valore restituito.

# Soluzione
```rust
fn scheda(nome: &str, livello: i32, oro: f64) -> String {
    format!("{nome} lv{livello} - {oro:.2} oro")
}
```
