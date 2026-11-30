---
title: Ownership e prestiti
type: order
xp: 30
---

# Spiegazione
Il concetto più famoso di Rust: ogni valore ha **un solo proprietario**. Quando passi una `String` a una funzione, la **sposti** e non puoi più usarla. Per evitarlo, la **presti** con un riferimento:

```rust
fn lunghezza(s: &String) -> usize {   // &: prestito in lettura
    s.len()
}
fn aggiungi_punto(s: &mut String) {   // &mut: prestito in scrittura
    s.push('!');
}

let mut t = String::from("ciao");
println!("{}", lunghezza(&t));
aggiungi_punto(&mut t);
```

Regola d'oro: tanti prestiti in lettura **oppure** un solo prestito in scrittura alla volta.

# Esempio
```rust
let a = String::from("x");
let b = a;              // a è stata spostata in b
// println!("{}", a);   // errore: a non è più valida
println!("{}", b);
```

# Esercizio
Riordina le righe della funzione `urla`, che prende in prestito **modificabile** una `String`, la trasforma in maiuscolo e le aggiunge tre punti esclamativi.

# Codice
```rust
fn urla(testo: &mut String) {
    let maiuscolo = testo.to_uppercase();
    testo.clear();
    testo.push_str(&maiuscolo);
    testo.push_str("!!!");
}
```

# Test
```rust
let mut s = String::from("attenti al drago");
urla(&mut s);
eq("urlato", s.as_str(), "ATTENTI AL DRAGO!!!");
let mut v = String::new();
urla(&mut v);
eq("stringa vuota", v.as_str(), "!!!");
```

# Suggerimenti
1. Prima crea la versione maiuscola, poi svuota la stringa originale.
2. Dopo averla svuotata, rimetti dentro il testo maiuscolo e infine i punti esclamativi.

# Soluzione
```rust
fn urla(testo: &mut String) {
    let maiuscolo = testo.to_uppercase();
    testo.clear();
    testo.push_str(&maiuscolo);
    testo.push_str("!!!");
}
```
