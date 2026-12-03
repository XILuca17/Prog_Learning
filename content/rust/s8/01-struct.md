---
title: "Struct"
type: code
xp: 25
---

# Spiegazione
Una `struct` raggruppa dati con un nome. Si crea indicando tutti i campi:

```rust
struct Eroe {
    nome: String,
    vita: i32,
}
let mut ada = Eroe { nome: String::from("Ada"), vita: 100 };
ada.vita -= 10;
```

# Esempio
```rust
struct Punto {
    x: i32,
    y: i32,
}

fn main() {
    let p = Punto { x: 3, y: 4 };
    println!("{}", p.x + p.y);
}
```

# Esercizio
Crea la `struct Pozione` con `nome: String`, `potenza: i32` e `usata: bool`, e la funzione `crea_pozione(nome: &str, potenza: i32) -> Pozione` (non usata).

# Codice
```rust
// scrivi qui la struct e la funzione
```

# Test
```rust
let mut p = crea_pozione("cura", 20);
eq("nome", p.nome.clone(), "cura".to_string());
eq("potenza", p.potenza, 20);
eq("non usata", p.usata, false);
p.usata = true;
eq("usata", p.usata, true);
```

# Suggerimenti
1. `Pozione { nome: nome.to_string(), potenza, usata: false }`
2. `potenza` da solo vale `potenza: potenza`.

# Soluzione
```rust
struct Pozione {
    nome: String,
    potenza: i32,
    usata: bool,
}

fn crea_pozione(nome: &str, potenza: i32) -> Pozione {
    Pozione {
        nome: nome.to_string(),
        potenza,
        usata: false,
    }
}
```
