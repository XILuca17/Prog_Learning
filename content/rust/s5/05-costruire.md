---
title: "Costruire testo pezzo per pezzo"
type: code
xp: 25
---

# Spiegazione
Una `String` `mut` si può far crescere in un ciclo; `push` aggiunge un carattere e `+=` un testo:

```rust
let mut s = String::new();
for i in 0..3 {
    s += "ab";
}
s.push('!');
```

# Esempio
```rust
let mut s = String::new();
for c in ['a', 'b', 'c'] {
    s.push(c);
    s.push('-');
}
println!("{s}");
```

# Esercizio
Completa `quadrato(n: usize) -> String`: n righe di n `#` separate da `"\n"` (senza a capo finale).

# Codice
```rust
fn quadrato(n: usize) -> String {
    // scrivi qui
    String::new()
}
```

# Test
```rust
eq("2", quadrato(2), "##\n##".to_string());
eq("3", quadrato(3), "###\n###\n###".to_string());
eq("0", quadrato(0), String::new());
```

# Suggerimenti
1. `s.push('#')` in un ciclo annidato.
2. Aggiungi `'\n'` solo tra le righe.

# Soluzione
```rust
fn quadrato(n: usize) -> String {
    let mut s = String::new();
    for r in 0..n {
        if r > 0 {
            s.push('\n');
        }
        for _ in 0..n {
            s.push('#');
        }
    }
    s
}
```
