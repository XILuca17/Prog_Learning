---
title: "Metodi che modificano: &mut self"
type: code
xp: 25
---

# Spiegazione
Un metodo che cambia l'oggetto riceve `&mut self`, e l'oggetto deve essere `let mut`:

```rust
impl Conto {
    fn deposita(&mut self, x: i32) {
        self.saldo += x;
    }
}
let mut c = Conto::new();
c.deposita(10);
```

# Esempio
```rust
struct Contatore { n: i32 }

impl Contatore {
    fn incrementa(&mut self) { self.n += 1; }
}
```

# Esercizio
Crea la `struct Eroe` (`nome: String`, `vita: i32`) con `new(nome: &str)` (vita 100), `vita(&self) -> i32`, `colpito(&mut self, danno: i32)` (minimo 0) e `cura(&mut self, n: i32)` (massimo 100).

# Codice
```rust
// scrivi qui la struct Eroe e il suo impl
```

# Test
```rust
let mut e = Eroe::new("Ada");
e.colpito(30);
eq("colpo", e.vita(), 70);
e.cura(50);
eq("massimo 100", e.vita(), 100);
e.colpito(500);
eq("minimo 0", e.vita(), 0);
```

# Suggerimenti
1. `fn colpito(&mut self, danno: i32)`
2. `.max(0)` e `.min(100)` tengono i limiti.

# Soluzione
```rust
struct Eroe {
    nome: String,
    vita: i32,
}

impl Eroe {
    fn new(nome: &str) -> Self {
        Eroe { nome: nome.to_string(), vita: 100 }
    }

    fn vita(&self) -> i32 {
        self.vita
    }

    fn colpito(&mut self, danno: i32) {
        self.vita = (self.vita - danno).max(0);
    }

    fn cura(&mut self, n: i32) {
        self.vita = (self.vita + n).min(100);
    }
}
```
