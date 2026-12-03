---
title: "Boss: l'arena degli oggetti"
type: boss
xp: 120
---

# Spiegazione
Nell'arena combattono oggetti.

# Esempio
```swift
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```swift
// scrivi qui la classe Combattente e la funzione duello
```

# Fase 1
Crea la classe `Combattente` con `nome`, `vita` (`private(set)`), `forza`, l'`init(nome:vita:forza:)` e i metodi `vivo() -> Bool` e `subisci(_ d: Int)` (vita minima 0).

# Test 1
```swift
let c = Combattente(nome: "A", vita: 30, forza: 10)
c.subisci(12)
eq("vita", c.vita, 18)
c.subisci(100)
eq("minimo 0", c.vita, 0)
eq("sconfitto", c.vivo(), false)
```

# Suggerimenti 1
1. Una `class` con il suo `init`.
2. `vita = max(vita - d, 0)`

# Fase 2
Aggiungi `colpisci(_ altro: Combattente)` e conformala a `CustomStringConvertible` → `"A: 30 PV"`.

# Test 2
```swift
let a = Combattente(nome: "A", vita: 30, forza: 10)
let b = Combattente(nome: "B", vita: 15, forza: 4)
a.colpisci(b)
eq("colpo", b.vita, 5)
eq("description", a.description, "A: 30 PV")
```

# Suggerimenti 2
1. `altro.subisci(forza)`
2. `var description: String { ... }`

# Fase 3
Scrivi la funzione `duello(_ a: Combattente, _ b: Combattente) -> String`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore.

# Test 3
```swift
eq("duello", duello(Combattente(nome: "Ada", vita: 20, forza: 8), Combattente(nome: "Bob", vita: 30, forza: 5)), "Ada")
```

# Suggerimenti 3
1. `while a.vivo() && b.vivo()`
2. b risponde solo se è vivo.

# Suggerimenti
1. Una `class` con il suo `init`.
2. `vita = max(vita - d, 0)`

# Soluzione
```swift
class Combattente: CustomStringConvertible {
    let nome: String
    private(set) var vita: Int
    let forza: Int

    init(nome: String, vita: Int, forza: Int) {
        self.nome = nome
        self.vita = vita
        self.forza = forza
    }

    func vivo() -> Bool { vita > 0 }

    func subisci(_ d: Int) {
        vita = max(vita - d, 0)
    }

    func colpisci(_ altro: Combattente) {
        altro.subisci(forza)
    }

    var description: String { "\(nome): \(vita) PV" }
}

func duello(_ a: Combattente, _ b: Combattente) -> String {
    while a.vivo() && b.vivo() {
        a.colpisci(b)
        if b.vivo() { b.colpisci(a) }
    }
    return a.vivo() ? a.nome : b.nome
}
```
