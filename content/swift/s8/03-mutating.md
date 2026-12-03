---
title: "Modificare se stessa: mutating"
type: code
xp: 25
---

# Spiegazione
I metodi di una struct **non** possono cambiarne le proprietà, a meno che siano `mutating`. `private(set)` permette di leggere ma non scrivere da fuori:

```swift
struct Conto {
    private(set) var saldo = 0
    mutating func deposita(_ x: Int) {
        saldo += x
    }
}
```

# Esempio
```swift
struct Contatore {
    var n = 0
    mutating func incrementa() { n += 1 }
}
```

# Esercizio
Crea la `struct Eroe` con `nome` e `vita` (`private(set)`, parte da 100) e i metodi `colpito(_ danno: Int)` (minimo 0) e `cura(_ n: Int)` (massimo 100).

# Codice
```swift
struct Eroe {
    // scrivi qui
}
```

# Test
```swift
var e = Eroe(nome: "Ada")
e.colpito(30)
eq("colpo", e.vita, 70)
e.cura(50)
eq("massimo 100", e.vita, 100)
e.colpito(500)
eq("minimo 0", e.vita, 0)
```

# Suggerimenti
1. Con `private(set)` serve un `init(nome:)` scritto da te.
2. I metodi che cambiano `vita` sono `mutating`.

# Soluzione
```swift
struct Eroe {
    let nome: String
    private(set) var vita = 100

    init(nome: String) {
        self.nome = nome
    }

    mutating func colpito(_ danno: Int) {
        vita = max(vita - danno, 0)
    }

    mutating func cura(_ n: Int) {
        vita = min(vita + n, 100)
    }
}
```
