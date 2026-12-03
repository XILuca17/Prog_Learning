---
title: "Può fallire: Result"
type: code
xp: 25
---

# Spiegazione
Un'operazione che può **fallire** restituisce un `Result`: `Ok(valore)` se va bene, `Err(errore)` se no.

```rust
fn preleva(saldo: i32, x: i32) -> Result<i32, String> {
    if x > saldo {
        Err(String::from("saldo insufficiente"))
    } else {
        Ok(saldo - x)
    }
}
match preleva(10, 50) {
    Ok(s) => println!("resta {s}"),
    Err(e) => println!("errore: {e}"),
}
```

# Esempio
```rust
let r: Result<i32, _> = "42".parse::<i32>();
println!("{:?}", r);
```

# Esercizio
Scrivi `eta_valida(testo: &str) -> Result<u32, String>`: `Ok(n)` se il testo è un numero tra 0 e 130; altrimenti `Err("non è un numero")` o `Err("fuori intervallo")`.

# Codice
```rust
fn eta_valida(testo: &str) -> Result<u32, String> {
    // scrivi qui
    Ok(0)
}
```

# Test
```rust
eq("valida", eta_valida("42"), Ok(42));
eq("testo", eta_valida("ciao"), Err("non è un numero".to_string()));
eq("troppo", eta_valida("200"), Err("fuori intervallo".to_string()));
```

# Suggerimenti
1. `match testo.parse::<u32>() { ... }`
2. Un caso con condizione: `Ok(n) if n <= 130 => Ok(n),`

# Soluzione
```rust
fn eta_valida(testo: &str) -> Result<u32, String> {
    match testo.parse::<u32>() {
        Ok(n) if n <= 130 => Ok(n),
        Ok(_) => Err("fuori intervallo".to_string()),
        Err(_) => Err("non è un numero".to_string()),
    }
}
```
