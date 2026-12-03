---
title: "Boss: lo zoo dei tratti"
type: boss
xp: 120
---

# Spiegazione
Nello zoo ogni animale fa a modo suo.

# Esempio
```rust
fn main() {
    // scrivi qui
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```rust
// scrivi qui l'enum e le funzioni
```

# Fase 1
Crea `enum Specie { Gatto, Cane }` e la funzione `verso(s: &Specie) -> &'static str` (`"miao"` o `"bau"`).

# Test 1
```rust
eq("gatto", verso(&Specie::Gatto), "miao");
eq("cane", verso(&Specie::Cane), "bau");
```

# Suggerimenti 1
1. `match s { Specie::Gatto => "miao", ... }`
2. Ricorda le virgole tra i casi.

# Fase 2
Aggiungi `crea(tipo: &str) -> Result<Specie, String>`: `"gatto"` o `"cane"`, altrimenti `Err("sconosciuto: TIPO")`.

# Test 2
```rust
eq("gatto", crea("gatto").map(|s| verso(&s)), Ok("miao"));
eq("pesce", crea("pesce").map(|s| verso(&s)), Err("sconosciuto: pesce".to_string()));
```

# Suggerimenti 2
1. `match tipo { "gatto" => Ok(Specie::Gatto), ... }`
2. `_ => Err(format!("sconosciuto: {tipo}"))`

# Fase 3
Aggiungi `coro(tipi: &[&str]) -> Result<String, String>`: i versi uniti da spazi; al primo tipo sconosciuto restituisci l'errore usando `?`.

# Test 3
```rust
eq("coro", coro(&["gatto", "cane", "gatto"]), Ok("miao bau miao".to_string()));
eq("errore", coro(&["cane", "drago"]), Err("sconosciuto: drago".to_string()));
```

# Suggerimenti 3
1. `let s = crea(t)?;` nel ciclo.
2. Raccogli i versi in un `Vec` e poi `join(" ")`.

# Suggerimenti
1. `match s { Specie::Gatto => "miao", ... }`
2. Ricorda le virgole tra i casi.

# Soluzione
```rust
enum Specie {
    Gatto,
    Cane,
}

fn verso(s: &Specie) -> &'static str {
    match s {
        Specie::Gatto => "miao",
        Specie::Cane => "bau",
    }
}

fn crea(tipo: &str) -> Result<Specie, String> {
    match tipo {
        "gatto" => Ok(Specie::Gatto),
        "cane" => Ok(Specie::Cane),
        _ => Err(format!("sconosciuto: {tipo}")),
    }
}

fn coro(tipi: &[&str]) -> Result<String, String> {
    let mut v = Vec::new();
    for t in tipi {
        let s = crea(t)?;
        v.push(verso(&s));
    }
    Ok(v.join(" "))
}
```
