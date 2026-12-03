---
title: "Struct"
type: code
xp: 25
---

# Spiegazione
Una `struct` raggruppa dati. Swift crea da solo l'**inizializzatore** con tutte le proprietà:

```swift
struct Eroe {
    let nome: String
    var vita = 100
}
var ada = Eroe(nome: "Ada")
ada.vita -= 10
```

# Esempio
```swift
struct Punto {
    var x: Int
    var y: Int
}
let p = Punto(x: 3, y: 4)
print(p.x + p.y)
```

# Esercizio
Crea la `struct Pozione` con `nome` (costante), `potenza` (costante) e `usata` (variabile, predefinito `false`).

# Codice
```swift
// scrivi qui la struct Pozione
```

# Test
```swift
var pz = Pozione(nome: "cura", potenza: 20)
eq("nome", pz.nome, "cura")
eq("potenza", pz.potenza, 20)
eq("non usata", pz.usata, false)
pz.usata = true
eq("usata", pz.usata, true)
```

# Suggerimenti
1. `let` per le costanti, `var` per ciò che cambia.
2. `var usata = false`

# Soluzione
```swift
struct Pozione {
    let nome: String
    let potenza: Int
    var usata = false
}
```
