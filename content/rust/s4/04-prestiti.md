---
title: "Prendere in prestito: &"
type: code
xp: 25
---

# Spiegazione
Spesso una funzione deve solo **leggere** un valore: allora lo prende **in prestito** con `&`, senza diventarne proprietaria. Chi chiama passa `&valore` e può continuare a usarlo:

```rust
fn lunghezza(s: &String) -> usize {
    s.len()
}
let nome = String::from("Ada");
lunghezza(&nome);
println!("{nome}");   // nome è ancora valida
```

Per i testi si usa di solito `&str`, che accetta sia `&String` sia `"testo"`.

# Esempio
```rust
fn conta_a(s: &str) -> usize {
    s.matches('a').count()
}
```

# Esercizio
Scrivi `piu_lunga<'a>(a: &'a str, b: &'a str) -> &'a str`: la più lunga delle due (a parità, la prima). Non preoccuparti di `'a`: dice solo che il risultato vive quanto gli argomenti.

# Codice
```rust
fn piu_lunga<'a>(a: &'a str, b: &'a str) -> &'a str {
    // scrivi qui
    b
}
```

# Test
```rust
let x = String::from("drago");
let y = String::from("re");
eq("drago", piu_lunga(&x, &y), "drago");
eq("pari", piu_lunga("elfo", "orco"), "elfo");
eq("ancora mie", x.len() + y.len(), 7);
```

# Suggerimenti
1. `.len()` dà la lunghezza.
2. Restituisci `a` o `b` così come sono.

# Soluzione
```rust
fn piu_lunga<'a>(a: &'a str, b: &'a str) -> &'a str {
    if b.len() > a.len() {
        b
    } else {
        a
    }
}
```
