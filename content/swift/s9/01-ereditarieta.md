---
title: "Ereditarietà e override"
type: code
xp: 25
---

# Spiegazione
Una classe può **ereditare** da un'altra (le struct no). La figlia ridefinisce i metodi con `override` e chiama l'init della madre con `super.init`:

```swift
class Personaggio {
    let nome: String
    init(nome: String) { self.nome = nome }
    func attacco() -> Int { 1 }
}

class Mago: Personaggio {
    var mana = 50
    override func attacco() -> Int { 5 }
}
```

# Esempio
```swift
class Animale {
    func verso() -> String { "..." }
}
class Gatto: Animale {
    override func verso() -> String { "miao" }
}
let a: Animale = Gatto()
print(a.verso())
```

# Esercizio
Data la classe `Personaggio`, crea `Mago` con `var mana = 50`, il metodo `incanta(_ costo: Int) -> Bool` e `attacco()` che vale 5.

# Codice
```swift
class Personaggio {
    let nome: String
    init(nome: String) { self.nome = nome }
    func saluta() -> String { "Ciao, sono \(nome)" }
    func attacco() -> Int { 1 }
}

// scrivi qui la classe Mago
```

# Test
```swift
let m = Mago(nome: "Merlo")
eq("saluta ereditato", m.saluta(), "Ciao, sono Merlo")
eq("incanta", m.incanta(20), true)
eq("mana", m.mana, 30)
eq("non basta", m.incanta(40), false)
let pg: Personaggio = m
eq("attacco", pg.attacco(), 5)
```

# Suggerimenti
1. `class Mago: Personaggio`
2. L'init di `Personaggio` viene ereditato da solo.

# Soluzione
```swift
class Personaggio {
    let nome: String
    init(nome: String) { self.nome = nome }
    func saluta() -> String { "Ciao, sono \(nome)" }
    func attacco() -> Int { 1 }
}

class Mago: Personaggio {
    var mana = 50

    func incanta(_ costo: Int) -> Bool {
        if costo > mana { return false }
        mana -= costo
        return true
    }

    override func attacco() -> Int { 5 }
}
```
