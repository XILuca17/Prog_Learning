---
title: "Boss: il bibliotecario oscuro"
type: boss
xp: 120
---

# Spiegazione
Il bibliotecario archivia tutto in dizionari.

# Esempio
```swift
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```swift
// scrivi qui le funzioni
```

# Fase 1
Scrivi `perIniziale(_ nomi: [String]) -> [Character: [String]]` (nell'ordine originale).

# Test 1
```swift
let g = perIniziale(["Ada", "Bob", "Alan"])
eq("A", g["A"] ?? [], ["Ada", "Alan"])
eq("B", g["B"] ?? [], ["Bob"])
```

# Suggerimenti 1
1. `n.first!` è l'iniziale.
2. `g[n.first!, default: []].append(n)`

# Fase 2
Aggiungi `piuFrequente(_ v: [String]) -> String?` (a parità, il primo in ordine alfabetico).

# Test 2
```swift
eq("frequente", piuFrequente(["b", "a", "b", "a", "c"]), "a")
```

# Suggerimenti 2
1. Conta, poi scorri `keys.sorted()`.
2. Aggiorna solo se il conteggio è strettamente maggiore.

# Fase 3
Aggiungi `mancanti(_ richiesti: [String], _ posseduti: [String]) -> [String]`: i richiesti non posseduti, ordinati e senza doppioni.

# Test 3
```swift
eq("mancanti", mancanti(["mappa", "corda", "torcia", "mappa"], ["corda"]), ["mappa", "torcia"])
```

# Suggerimenti 3
1. `Set(richiesti).subtracting(posseduti)`
2. Poi `.sorted()`.

# Suggerimenti
1. `n.first!` è l'iniziale.
2. `g[n.first!, default: []].append(n)`

# Soluzione
```swift
func perIniziale(_ nomi: [String]) -> [Character: [String]] {
    var g: [Character: [String]] = [:]
    for n in nomi {
        g[n.first!, default: []].append(n)
    }
    return g
}

func piuFrequente(_ v: [String]) -> String? {
    var c: [String: Int] = [:]
    for x in v { c[x, default: 0] += 1 }
    var best: String? = nil
    var n = 0
    for k in c.keys.sorted() {
        if c[k]! > n {
            best = k
            n = c[k]!
        }
    }
    return best
}

func mancanti(_ richiesti: [String], _ posseduti: [String]) -> [String] {
    return Set(richiesti).subtracting(posseduti).sorted()
}
```
