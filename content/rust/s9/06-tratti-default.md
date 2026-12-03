---
title: "Metodi predefiniti nei tratti"
type: code
xp: 25
---

# Spiegazione
Un tratto può dare un'implementazione **predefinita** a un metodo, che può usare gli altri metodi del tratto. Chi lo implementa può tenerla o sostituirla:

```rust
trait Animale {
    fn nome(&self) -> String;
    fn verso(&self) -> String;
    fn presentati(&self) -> String {
        format!("{} fa {}", self.nome(), self.verso())
    }
}
```

# Esempio
```rust
trait Saluta {
    fn nome(&self) -> String;
    fn ciao(&self) -> String {
        format!("Ciao da {}", self.nome())
    }
}
```

# Esercizio
Crea il tratto `Animale` come nell'esempio (con `presentati` predefinito) e le struct `Gatto` e `Cane` con il campo `nome: String`, che fanno `"miao"` e `"bau"`.

# Codice
```rust
// scrivi qui il tratto Animale e le struct
```

# Test
```rust
eq("gatto", Gatto { nome: "Micio".to_string() }.presentati(), "Micio fa miao".to_string());
let a: &dyn Animale = &Cane { nome: "Fido".to_string() };
eq("cane", a.presentati(), "Fido fa bau".to_string());
```

# Suggerimenti
1. `presentati` ha un corpo dentro il tratto.
2. Le struct implementano solo `nome` e `verso`.

# Soluzione
```rust
trait Animale {
    fn nome(&self) -> String;
    fn verso(&self) -> String;
    fn presentati(&self) -> String {
        format!("{} fa {}", self.nome(), self.verso())
    }
}

struct Gatto {
    nome: String,
}

struct Cane {
    nome: String,
}

impl Animale for Gatto {
    fn nome(&self) -> String {
        self.nome.clone()
    }
    fn verso(&self) -> String {
        "miao".to_string()
    }
}

impl Animale for Cane {
    fn nome(&self) -> String {
        self.nome.clone()
    }
    fn verso(&self) -> String {
        "bau".to_string()
    }
}
```
