---
title: "Scorrere un dizionario"
type: code
xp: 25
---

# Spiegazione
Un dizionario non ha un ordine preciso: per scorrerlo in ordine si ordinano le chiavi.

```swift
for (nome, voto) in voti { print(nome, voto) }
for nome in voti.keys.sorted() { print(nome, voti[nome]!) }
```

Il `!` "apre" un opzionale quando sei **sicuro** che non sia `nil`.

# Esempio
```swift
let m = ["b": 2, "a": 1]
for k in m.keys.sorted() {
    print(k, m[k]!)
}
```

# Esercizio
Completa `promossi(_ voti: [String: Int])`: i nomi con voto almeno 6, in ordine alfabetico.

# Codice
```swift
func promossi(_ voti: [String: Int]) -> [String] {
    // scrivi qui
    return []
}
```

# Test
```swift
eq("promossi", promossi(["Zoe": 7, "Bob": 5, "Ada": 6, "Cid": 10]), ["Ada", "Cid", "Zoe"])
```

# Suggerimenti
1. `for nome in voti.keys.sorted()`
2. `voti[nome]!` è sicuro: la chiave c'è.

# Soluzione
```swift
func promossi(_ voti: [String: Int]) -> [String] {
    var r: [String] = []
    for nome in voti.keys.sorted() {
        if voti[nome]! >= 6 {
            r.append(nome)
        }
    }
    return r
}
```
