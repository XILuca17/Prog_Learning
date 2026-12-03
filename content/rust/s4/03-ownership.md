---
title: "Ownership: chi possiede un valore"
type: code
xp: 25
---

# Spiegazione
In Rust ogni valore ha **un solo proprietario**. Assegnando una `String` a un'altra variabile, o passandola a una funzione, la proprietà si **sposta** (*move*) e la vecchia variabile non si può più usare. Per avere una copia vera si usa `.clone()`:

```rust
let a = String::from("drago");
let b = a;            // a è stata spostata in b
// println!("{a}");   // ERRORE: a non è più valida
let c = b.clone();    // copia: b e c sono valide
```

I numeri (`i32`, `f64`, `bool`…) invece si copiano da soli.

# Esempio
```rust
let a = String::from("pixel");
let b = a.clone();
println!("{a} {b}");
```

# Esercizio
Scrivi `raddoppia(s: String) -> String` che restituisce il testo ripetuto due volte (`"ab"` → `"abab"`). Nel test la stringa viene usata anche **dopo** la chiamata: per questo chi chiama passa un `clone()`.

# Codice
```rust
fn raddoppia(s: String) -> String {
    // scrivi qui
    s
}
```

# Test
```rust
let parola = String::from("ab");
eq("doppia", raddoppia(parola.clone()), "abab".to_string());
eq("ancora valida", parola, "ab".to_string());
```

# Suggerimenti
1. `let copia = s.clone();`
2. `s + &copia` unisce una `String` e un prestito.

# Soluzione
```rust
fn raddoppia(s: String) -> String {
    let copia = s.clone();
    s + &copia
}
```
