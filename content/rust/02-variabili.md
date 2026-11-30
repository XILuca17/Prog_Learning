---
title: let e mut
type: bug
xp: 20
---

# Spiegazione
In Rust le variabili sono **immutabili** per default:

```rust
let x = 5;
// x = 6;        // errore! x non è mutabile
let mut y = 5;   // con mut si può cambiare
y += 1;
```

Rust è rigoroso con i tipi: `i32` (intero), `f64` (decimale), `bool`, `char`, `String`. Non converte da solo tra `i32` e `f64`: serve `as`, per esempio `x as f64`.

# Esempio
```rust
fn main() {
    let mut energia = 10;
    energia -= 3;
    let media = energia as f64 / 2.0;
    println!("{energia} {media}");   // 7 3.5
}
```

# Esercizio
La funzione `media(a, b, c)` deve restituire la media dei tre numeri come `f64`. Il programma non compila: leggi gli errori del compilatore e correggi.

# Codice
```rust
fn media(a: i32, b: i32, c: i32) -> f64 {
    let somma = 0;
    somma = a + b + c;
    somma / 3.0
}

fn main() {
    println!("{}", media(1, 2, 4));
}
```

# Test
```rust
eq("media 1 2 4", media(1, 2, 4), 7.0 / 3.0);
eq("media 3 3 3", media(3, 3, 3), 3.0);
eq("media con negativi", media(-3, 0, 3), 0.0);
```

# Suggerimenti
1. `somma` viene cambiata dopo la dichiarazione: deve essere `mut`.
2. Non puoi dividere un `i32` per un `f64`: converti con `somma as f64`.
3. Nota: l'ultima riga di una funzione **senza** punto e virgola è il valore restituito.

# Soluzione
```rust
fn media(a: i32, b: i32, c: i32) -> f64 {
    let mut somma = 0;
    somma = a + b + c;
    somma as f64 / 3.0
}

fn main() {
    println!("{}", media(1, 2, 4));
}
```
