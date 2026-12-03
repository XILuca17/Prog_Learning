---
title: "Leggere il codice"
type: predict
xp: 20
---

# Spiegazione
Ricorda: tra interi `/` è intera; `print!` non va a capo; un `f64` con valore intero si stampa senza decimali (`3`), ma `{:.1}` ne mostra uno.

# Esempio
```rust
print!("a");
println!("b");
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```rust
fn main() {
    let x = 7;
    let y = 2;
    println!("{}", x / y);
    println!("{}", x % y);
    println!("{}", x as f64 / y as f64);
    println!("{x} + {y} = {}", x + y);
    println!("{}", x > y);
    println!("{:.1}", 3.0);
    print!("A");
    println!("B");
}
```

# Suggerimenti
1. `7 as f64 / 2 as f64` fa 3.5.
2. `{:.1}` con 3.0 stampa `3.0`.

# Soluzione
```
3
1
3.5
7 + 2 = 9
true
3.0
AB
```
