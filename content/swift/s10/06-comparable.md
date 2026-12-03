---
title: "Rendere confrontabile: Comparable"
type: code
xp: 25
---

# Spiegazione
Se un tuo tipo adotta `Comparable` (definendo `<`), puoi usarlo con `sorted()`, `max()` e `min()`. Adottando `Equatable` puoi usare `==` (Swift lo genera da solo per le struct):

```swift
struct Carta: Comparable {
    let valore: Int
    static func < (a: Carta, b: Carta) -> Bool {
        a.valore < b.valore
    }
}
[Carta(valore: 7), Carta(valore: 2)].max()
```

# Esempio
```swift
struct Punti: Comparable {
    let n: Int
    static func < (a: Punti, b: Punti) -> Bool { a.n < b.n }
}
print([Punti(n: 3), Punti(n: 9)].max()!.n)
```

# Esercizio
Crea la struct `Giocatore: Comparable` con `nome` e `punti`, dove `<` mette prima chi ha **più** punti e, a parità, il nome in ordine alfabetico. Così `sorted()` darà la classifica.

# Codice
```swift
// scrivi qui la struct Giocatore
```

# Test
```swift
let cl = [Giocatore(nome: "Bob", punti: 5), Giocatore(nome: "Zoe", punti: 9), Giocatore(nome: "Ada", punti: 9)].sorted()
eq("classifica", cl.map { $0.nome }, ["Ada", "Zoe", "Bob"])
eq("uguali", Giocatore(nome: "a", punti: 1), Giocatore(nome: "a", punti: 1))
```

# Suggerimenti
1. `static func < (a: Giocatore, b: Giocatore) -> Bool`
2. Più punti viene prima: `a.punti > b.punti`.

# Soluzione
```swift
struct Giocatore: Comparable {
    let nome: String
    let punti: Int

    static func < (a: Giocatore, b: Giocatore) -> Bool {
        if a.punti != b.punti {
            return a.punti > b.punti
        }
        return a.nome < b.nome
    }
}
```
