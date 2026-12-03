---
title: "Generics"
type: code
xp: 25
---

# Spiegazione
I **generics** rendono una funzione o un tipo valido per qualsiasi tipo `T`. Con i **vincoli** si chiede che `T` sappia fare qualcosa, ad esempio `PartialOrd` (si può confrontare con `<`):

```rust
fn massimo<T: PartialOrd>(a: T, b: T) -> T {
    if a > b { a } else { b }
}
massimo(3, 9)          // 9
massimo("re", "elfo")  // "re"

struct Scatola<T> { contenuto: T }
```

# Esempio
```rust
fn primo<T: Clone>(v: &[T]) -> Option<T> {
    v.first().cloned()
}
```

# Esercizio
Crea la struct generica `Pila<T>` con un campo `dati: Vec<T>`, e i metodi `new()`, `metti(&mut self, x: T)`, `togli(&mut self) -> Option<T>` e `quanti(&self) -> usize`.

# Codice
```rust
// scrivi qui la struct Pila<T> e il suo impl
```

# Test
```rust
let mut p = Pila::new();
p.metti(1);
p.metti(2);
p.metti(3);
eq("quanti", p.quanti(), 3);
eq("ultimo", p.togli(), Some(3));
let mut s: Pila<&str> = Pila::new();
s.metti("a");
eq("str", s.togli(), Some("a"));
eq("vuota", s.togli(), None);
```

# Suggerimenti
1. `impl<T> Pila<T> { ... }`
2. `self.dati.pop()` toglie l'ultimo o dà `None`.

# Soluzione
```rust
struct Pila<T> {
    dati: Vec<T>,
}

impl<T> Pila<T> {
    fn new() -> Self {
        Pila { dati: Vec::new() }
    }

    fn metti(&mut self, x: T) {
        self.dati.push(x);
    }

    fn togli(&mut self) -> Option<T> {
        self.dati.pop()
    }

    fn quanti(&self) -> usize {
        self.dati.len()
    }
}
```
