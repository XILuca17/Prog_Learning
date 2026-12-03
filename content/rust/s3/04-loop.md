---
title: "Ciclo infinito: loop"
type: code
xp: 25
---

# Spiegazione
`loop` ripete per sempre finché non incontra `break`. Il `break` può anche **restituire un valore**:

```rust
let mut n = 1;
let risultato = loop {
    n *= 2;
    if n > 100 {
        break n;
    }
};
```

# Esempio
```rust
let mut x = 0;
loop {
    x += 3;
    if x > 10 { break; }
}
println!("{x}");
```

# Esercizio
Completa `somma_cifre(numero: u32) -> u32` con un `loop` (per 0 dà 0).

# Codice
```rust
fn somma_cifre(numero: u32) -> u32 {
    // scrivi qui
    1
}
```

# Test
```rust
eq("2024", somma_cifre(2024), 8);
eq("999", somma_cifre(999), 27);
eq("0", somma_cifre(0), 0);
```

# Suggerimenti
1. `s += n % 10;` poi `n /= 10;`
2. Quando `n == 0`, `break s`.

# Soluzione
```rust
fn somma_cifre(numero: u32) -> u32 {
    let mut n = numero;
    let mut s = 0;
    loop {
        s += n % 10;
        n /= 10;
        if n == 0 {
            break s;
        }
    }
}
```
