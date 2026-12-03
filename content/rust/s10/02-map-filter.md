---
title: "Iteratori: map e filter"
type: code
xp: 25
---

# Spiegazione
`.iter()` crea un **iteratore**; si concatenano trasformazioni e alla fine `.collect()` raccoglie:

```rust
let quadrati_pari: Vec<i32> = numeri.iter()
    .filter(|&&x| x % 2 == 0)    // tiene i pari
    .map(|&x| x * x)             // li trasforma
    .collect();
```

I `&` servono perché `iter()` dà dei riferimenti.

# Esempio
```rust
let v = vec![1, 2, 3, 4];
let g: Vec<i32> = v.iter().filter(|&&x| x > 2).map(|&x| x * 10).collect();
println!("{:?}", g);
```

# Esercizio
Completa `lunghezze_lunghe(parole: &[&str]) -> Vec<usize>` (le lunghezze delle parole con più di 3 lettere) e `numeri_validi(testi: &[&str]) -> Vec<i32>` (con `filter_map` e `parse().ok()`), senza cicli.

# Codice
```rust
fn lunghezze_lunghe(parole: &[&str]) -> Vec<usize> {
    // scrivi qui
    Vec::new()
}

fn numeri_validi(testi: &[&str]) -> Vec<i32> {
    // scrivi qui
    Vec::new()
}
```

# Test
```rust
eq("lunghe", lunghezze_lunghe(&["re", "drago", "elfo", "su"]), vec![5, 4]);
eq("validi", numeri_validi(&["3", "x", "-1", ""]), vec![3, -1]);
```

# Suggerimenti
1. `.filter(|p| p.len() > 3).map(|p| p.len()).collect()`
2. `filter_map(|t| t.parse().ok())`

# Soluzione
```rust
fn lunghezze_lunghe(parole: &[&str]) -> Vec<usize> {
    parole.iter().filter(|p| p.len() > 3).map(|p| p.len()).collect()
}

fn numeri_validi(testi: &[&str]) -> Vec<i32> {
    testi.iter().filter_map(|t| t.parse().ok()).collect()
}
```
