---
title: "Trovare il migliore"
type: code
xp: 25
---

# Spiegazione
```rust
giocatori.iter().max_by_key(|g| g.punti)      // Option<&Giocatore>
giocatori.iter().min_by_key(|g| g.eta)
v.iter().position(|&x| x == 9)
v.iter().find(|&&x| x > 5)                    // Option<&i32>
```

# Esempio
```rust
let v = vec![3, 9, 2];
println!("{:?} {:?}", v.iter().max(), v.iter().find(|&&x| x > 2));
```

# Esercizio
Data la struct `Eroe`, completa `piu_forte(v: &[Eroe]) -> Option<String>` (il nome di chi ha più punti) e `primo_sopra(v: &[Eroe], soglia: i32) -> Option<String>` (il nome del primo con punti oltre la soglia), con `max_by_key` e `find`.

# Codice
```rust
struct Eroe {
    nome: String,
    punti: i32,
}

fn piu_forte(v: &[Eroe]) -> Option<String> {
    // scrivi qui
    None
}

fn primo_sopra(v: &[Eroe], soglia: i32) -> Option<String> {
    // scrivi qui
    None
}
```

# Test
```rust
let v = vec![Eroe { nome: "Bob".to_string(), punti: 5 }, Eroe { nome: "Ada".to_string(), punti: 9 }, Eroe { nome: "Cid".to_string(), punti: 7 }];
eq("più forte", piu_forte(&v), Some("Ada".to_string()));
eq("vuoto", piu_forte(&[]), None);
eq("sopra 6", primo_sopra(&v, 6), Some("Ada".to_string()));
eq("sopra 10", primo_sopra(&v, 10), None);
```

# Suggerimenti
1. `.max_by_key(|e| e.punti).map(|e| e.nome.clone())`
2. `.find(|e| e.punti > soglia)`

# Soluzione
```rust
struct Eroe {
    nome: String,
    punti: i32,
}

fn piu_forte(v: &[Eroe]) -> Option<String> {
    v.iter().max_by_key(|e| e.punti).map(|e| e.nome.clone())
}

fn primo_sopra(v: &[Eroe], soglia: i32) -> Option<String> {
    v.iter().find(|e| e.punti > soglia).map(|e| e.nome.clone())
}
```
