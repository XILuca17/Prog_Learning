---
title: "Prestiti modificabili: &mut"
type: code
xp: 25
---

# Spiegazione
Con `&mut` una funzione può **modificare** il valore di chi la chiama. La variabile deve essere `mut` e si passa con `&mut`; dentro, `*` accede al valore:

```rust
fn raddoppia(n: &mut i32) {
    *n *= 2;
}
let mut oro = 5;
raddoppia(&mut oro);   // oro ora vale 10
```

# Esempio
```rust
fn azzera(x: &mut i32) {
    *x = 0;
}
```

# Esercizio
Scrivi `colpisci(vita: &mut i32, danno: i32)` (vita minima 0) e `aggiungi_bonus(punti: &mut Vec<i32>, bonus: i32)` che aggiunge `bonus` a ogni elemento.

# Codice
```rust
// scrivi qui le funzioni
```

# Test
```rust
let mut pv = 10;
colpisci(&mut pv, 4);
eq("colpo", pv, 6);
colpisci(&mut pv, 50);
eq("minimo 0", pv, 0);
let mut v = vec![1, 2, 3];
aggiungi_bonus(&mut v, 10);
eq("bonus", v, vec![11, 12, 13]);
```

# Suggerimenti
1. `*vita = (*vita - danno).max(0);`
2. `for p in punti.iter_mut() { *p += bonus; }`

# Soluzione
```rust
fn colpisci(vita: &mut i32, danno: i32) {
    *vita = (*vita - danno).max(0);
}

fn aggiungi_bonus(punti: &mut Vec<i32>, bonus: i32) {
    for p in punti.iter_mut() {
        *p += bonus;
    }
}
```
