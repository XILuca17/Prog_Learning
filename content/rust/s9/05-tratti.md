---
title: "Tratti"
type: code
xp: 25
---

# Spiegazione
Un **tratto** (*trait*) elenca dei metodi che un tipo promette di avere, come le interfacce di altri linguaggi:

```rust
trait Forma {
    fn area(&self) -> f64;
}
struct Quadrato { lato: f64 }
impl Forma for Quadrato {
    fn area(&self) -> f64 { self.lato * self.lato }
}
```

Una funzione può accettare **qualsiasi** tipo che lo implementa con `&dyn Forma` (o `&impl Forma`).

# Esempio
```rust
trait Saluto {
    fn ciao(&self) -> String;
}

struct Gatto;

impl Saluto for Gatto {
    fn ciao(&self) -> String { "miao".to_string() }
}
```

# Esercizio
Crea il tratto `Forma` con `area(&self) -> f64`, le struct `Cerchio { r: f64 }` (area `3.0 * r * r`) e `Rett { b: f64, h: f64 }`, e la funzione `area_totale(forme: &[&dyn Forma]) -> f64`.

# Codice
```rust
// scrivi qui il tratto, le struct e area_totale
```

# Test
```rust
eq("cerchio", Cerchio { r: 10.0 }.area(), 300.0);
eq("totale", area_totale(&[&Cerchio { r: 10.0 }, &Rett { b: 2.0, h: 3.0 }]), 306.0);
eq("vuoto", area_totale(&[]), 0.0);
```

# Suggerimenti
1. `trait Forma { fn area(&self) -> f64; }`
2. `impl Forma for Cerchio { ... }`

# Soluzione
```rust
trait Forma {
    fn area(&self) -> f64;
}

struct Cerchio {
    r: f64,
}

struct Rett {
    b: f64,
    h: f64,
}

impl Forma for Cerchio {
    fn area(&self) -> f64 {
        3.0 * self.r * self.r
    }
}

impl Forma for Rett {
    fn area(&self) -> f64 {
        self.b * self.h
    }
}

fn area_totale(forme: &[&dyn Forma]) -> f64 {
    let mut t = 0.0;
    for f in forme {
        t += f.area();
    }
    t
}
```
