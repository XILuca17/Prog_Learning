---
title: "Boss: l'app dei promemoria"
type: boss
xp: 100
---

# Spiegazione
Stai costruendo il cuore di un'app di promemoria per iPhone! Userai struct, enum, array, dizionari, optional e closure.

Un **enum** elenca i casi possibili:

```swift
enum Priorita: Int {
    case bassa = 1, media, alta
}
let p = Priorita.alta
print(p.rawValue)    // 3
```

# Esempio
```swift
let lista = [3, 9, 4]
print(lista.max() ?? 0)                       // 9
print(Dictionary(grouping: lista) { $0 % 2 }) // raggruppa pari e dispari
```

# Esercizio
`Priorita` e `Promemoria` sono già pronti. Scrivi lo struct `Agenda` con:

1. `mutating func aggiungi(_ titolo: String, _ priorita: Priorita)`
2. `mutating func completa(_ titolo: String) -> Bool` → segna come fatto il primo promemoria con quel titolo non ancora fatto; `false` se non lo trova
3. `func daFare() -> [String]` → i titoli non fatti, dalla priorità **più alta** alla più bassa (a parità, in ordine di inserimento)
4. `func piuUrgente() -> String?` → il primo di `daFare()`, oppure `nil`

# Codice
```swift
enum Priorita: Int {
    case bassa = 1, media, alta
}

struct Promemoria {
    let titolo: String
    let priorita: Priorita
    var fatto = false
}

struct Agenda {
    var elenco: [Promemoria] = []
}
```

# Fase 1
Scrivi `aggiungi` e `daFare()` (priorità più alta prima, poi ordine di inserimento).

# Test 1
```swift
var a1 = Agenda()
a1.aggiungi("Comprare il latte", .bassa)
a1.aggiungi("Consegnare il progetto", .alta)
a1.aggiungi("Chiamare la nonna", .media)
a1.aggiungi("Pagare la bolletta", .alta)
eq("ordine", a1.daFare(), ["Consegnare il progetto", "Pagare la bolletta", "Chiamare la nonna", "Comprare il latte"])
```

# Fase 2
Scrivi `piuUrgente()`.

# Test 2
```swift
var a2 = Agenda()
eq("vuota", a2.piuUrgente(), nil)
a2.aggiungi("Comprare il latte", .bassa)
a2.aggiungi("Consegnare il progetto", .alta)
eq("più urgente", a2.piuUrgente(), "Consegnare il progetto")
```

# Fase 3
Scrivi `completa(_:)`.

# Test 3
```swift
var a3 = Agenda()
a3.aggiungi("Consegnare il progetto", .alta)
a3.aggiungi("Pagare la bolletta", .alta)
eq("completa", a3.completa("Consegnare il progetto"), true)
eq("non esiste", a3.completa("Volare"), false)
eq("dopo", a3.piuUrgente(), "Pagare la bolletta")
eq("rimasti", a3.daFare().count, 1)
```

# Suggerimenti
1. In `completa` cerca l'indice con `elenco.firstIndex { $0.titolo == titolo && !$0.fatto }` e poi imposta `elenco[i].fatto = true`.
2. In `daFare` usa `enumerated()` per ricordare l'ordine di inserimento, poi `sorted` con un confronto su `priorita.rawValue` (decrescente) e indice (crescente).
3. `piuUrgente` può essere semplicemente `daFare().first`.

# Soluzione
```swift
enum Priorita: Int {
    case bassa = 1, media, alta
}

struct Promemoria {
    let titolo: String
    let priorita: Priorita
    var fatto = false
}

struct Agenda {
    var elenco: [Promemoria] = []

    mutating func aggiungi(_ titolo: String, _ priorita: Priorita) {
        elenco.append(Promemoria(titolo: titolo, priorita: priorita))
    }

    mutating func completa(_ titolo: String) -> Bool {
        guard let i = elenco.firstIndex(where: { $0.titolo == titolo && !$0.fatto }) else { return false }
        elenco[i].fatto = true
        return true
    }

    func daFare() -> [String] {
        return elenco.enumerated()
            .filter { !$0.element.fatto }
            .sorted {
                if $0.element.priorita.rawValue != $1.element.priorita.rawValue {
                    return $0.element.priorita.rawValue > $1.element.priorita.rawValue
                }
                return $0.offset < $1.offset
            }
            .map { $0.element.titolo }
    }

    func piuUrgente() -> String? {
        return daFare().first
    }
}
```
