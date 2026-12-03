---
title: "Più casi: else if"
type: code
xp: 25
---

# Spiegazione
```rust
if voto >= 9 {
    "ottimo"
} else if voto >= 6 {
    "sufficiente"
} else {
    "insufficiente"
}
```

# Esempio
```rust
let t = 18;
if t > 25 {
    println!("caldo");
} else if t > 15 {
    println!("mite");
} else {
    println!("freddo");
}
```

# Esercizio
Completa `rango(punti: i32) -> &'static str`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.

# Codice
```rust
fn rango(punti: i32) -> &'static str {
    // scrivi qui
    ""
}
```

# Test
```rust
eq("95", rango(95), "oro");
eq("70", rango(70), "argento");
eq("55", rango(55), "bronzo");
eq("10", rango(10), "nessuno");
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. Ogni ramo restituisce un testo senza `;`.

# Soluzione
```rust
fn rango(punti: i32) -> &'static str {
    if punti >= 90 {
        "oro"
    } else if punti >= 70 {
        "argento"
    } else if punti >= 50 {
        "bronzo"
    } else {
        "nessuno"
    }
}
```
