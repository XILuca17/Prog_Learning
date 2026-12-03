---
title: "Passare l'errore: l'operatore ?"
type: code
xp: 25
---

# Spiegazione
Dentro una funzione che restituisce `Result`, l'operatore `?` dopo un'operazione fa così: se è `Ok`, prende il valore; se è `Err`, **restituisce subito** quell'errore.

```rust
fn somma_testi(a: &str, b: &str) -> Result<i32, std::num::ParseIntError> {
    let x = a.parse::<i32>()?;
    let y = b.parse::<i32>()?;
    Ok(x + y)
}
```

# Esempio
```rust
fn doppio(s: &str) -> Result<i32, std::num::ParseIntError> {
    let n: i32 = s.parse()?;
    Ok(n * 2)
}
```

# Esercizio
Scrivi `area_da_testo(testo: &str) -> Result<i32, String>`: il testo è come `"3x4"`; restituisci l'area. Usa `?` con `ok_or("formato errato")` per lo `split_once('x')` e `map_err(|_| "numero errato")` per i `parse`.

# Codice
```rust
fn area_da_testo(testo: &str) -> Result<i32, String> {
    // scrivi qui
    Ok(0)
}
```

# Test
```rust
eq("3x4", area_da_testo("3x4"), Ok(12));
eq("senza x", area_da_testo("34"), Err("formato errato".to_string()));
eq("non numero", area_da_testo("ax4"), Err("numero errato".to_string()));
```

# Suggerimenti
1. `testo.split_once('x')` dà un `Option<(&str, &str)>`.
2. `ok_or(...)?` e `map_err(...)?` trasformano e passano l'errore.

# Soluzione
```rust
fn area_da_testo(testo: &str) -> Result<i32, String> {
    let (a, b) = testo.split_once('x').ok_or("formato errato")?;
    let base: i32 = a.parse().map_err(|_| "numero errato")?;
    let altezza: i32 = b.parse().map_err(|_| "numero errato")?;
    Ok(base * altezza)
}
```
