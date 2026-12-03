---
title: "Enum con dati"
type: code
xp: 25
---

# Spiegazione
Un `enum` elenca dei casi (*varianti*), e ognuno può **portare dei dati**. `match` li separa ed estrae i valori:

```rust
enum Mossa {
    Attacco(i32),
    Cura { punti: i32 },
    Fuga,
}

match m {
    Mossa::Attacco(d) => ...,
    Mossa::Cura { punti } => ...,
    Mossa::Fuga => ...,
}
```

# Esempio
```rust
#[derive(Debug)]
enum Direzione { Nord, Est, Sud, Ovest }

fn main() {
    println!("{:?}", Direzione::Est);
}
```

# Esercizio
Dato `enum Mossa`, scrivi `applica(vita: i32, m: Mossa) -> i32`: l'attacco toglie il danno, la cura aggiunge i punti, la fuga lascia la vita com'è.

# Codice
```rust
enum Mossa {
    Attacco(i32),
    Cura { punti: i32 },
    Fuga,
}

// scrivi qui la funzione applica
```

# Test
```rust
eq("attacco", applica(50, Mossa::Attacco(12)), 38);
eq("cura", applica(50, Mossa::Cura { punti: 5 }), 55);
eq("fuga", applica(50, Mossa::Fuga), 50);
```

# Suggerimenti
1. `Mossa::Attacco(d) => vita - d,`
2. Il `match` deve coprire tutte le varianti.

# Soluzione
```rust
enum Mossa {
    Attacco(i32),
    Cura { punti: i32 },
    Fuga,
}

fn applica(vita: i32, m: Mossa) -> i32 {
    match m {
        Mossa::Attacco(d) => vita - d,
        Mossa::Cura { punti } => vita + punti,
        Mossa::Fuga => vita,
    }
}
```
