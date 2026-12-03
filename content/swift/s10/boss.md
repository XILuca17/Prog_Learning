---
title: "Boss: il Re di Swift"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss usa tutto il linguaggio moderno.

# Esempio
```swift
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```swift
// scrivi qui la struct Eroe e le funzioni
```

# Fase 1
Crea la struct `Eroe` con `nome` e `punti`, e `classifica(_ v: [Eroe]) -> [String]`: i nomi per punti decrescenti (a parità, alfabetico).

# Test 1
```swift
eq("classifica", classifica([Eroe(nome: "Bob", punti: 5), Eroe(nome: "Zoe", punti: 9), Eroe(nome: "Ada", punti: 9)]), ["Ada", "Zoe", "Bob"])
```

# Suggerimenti 1
1. `v.sorted { ... }.map { $0.nome }`
2. Confronta i punti, poi i nomi.

# Fase 2
Aggiungi `migliore(_ v: [Eroe]) -> Eroe?` e `media(_ v: [Eroe]) -> Double` (0 se vuoto).

# Test 2
```swift
eq("migliore", migliore([Eroe(nome: "Bob", punti: 5), Eroe(nome: "Ada", punti: 9)])?.nome, "Ada")
check("vuoto", migliore([]) == nil, "con la lista vuota serve nil")
eq("media", media([Eroe(nome: "a", punti: 4), Eroe(nome: "b", punti: 6)]), 5.0)
eq("media vuota", media([]), 0.0)
```

# Suggerimenti 2
1. `v.max { $0.punti < $1.punti }`
2. `Double(v.reduce(0) { $0 + $1.punti }) / Double(v.count)`

# Fase 3
Aggiungi `promossi(_ v: [Eroe], soglia: Int) -> [String]`: i nomi di chi ha almeno la soglia, nell'ordine originale.

# Test 3
```swift
eq("promossi", promossi([Eroe(nome: "Ada", punti: 9), Eroe(nome: "Bob", punti: 3), Eroe(nome: "Cid", punti: 6)], soglia: 6), ["Ada", "Cid"])
```

# Suggerimenti 3
1. `.filter { $0.punti >= soglia }`
2. Poi `.map { $0.nome }`.

# Suggerimenti
1. `v.sorted { ... }.map { $0.nome }`
2. Confronta i punti, poi i nomi.

# Soluzione
```swift
struct Eroe {
    let nome: String
    let punti: Int
}

func classifica(_ v: [Eroe]) -> [String] {
    return v.sorted { $0.punti != $1.punti ? $0.punti > $1.punti : $0.nome < $1.nome }.map { $0.nome }
}

func migliore(_ v: [Eroe]) -> Eroe? {
    return v.max { $0.punti < $1.punti }
}

func media(_ v: [Eroe]) -> Double {
    if v.isEmpty { return 0 }
    return Double(v.reduce(0) { $0 + $1.punti }) / Double(v.count)
}

func promossi(_ v: [Eroe], soglia: Int) -> [String] {
    return v.filter { $0.punti >= soglia }.map { $0.nome }
}
```
