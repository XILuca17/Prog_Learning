---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per funzioni.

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
Scrivi `converti(_ gradi: Double, verso: String = "F") -> Double`: `"F"` da Celsius a Fahrenheit, `"C"` il contrario.

# Test 1
```swift
eq("37", converti(37), 98.6)
eq("212 F", converti(212, verso: "C"), 100.0)
```

# Suggerimenti 1
1. Un valore predefinito.
2. Il contrario: `(gradi - 32) * 5 / 9`.

# Fase 2
Aggiungi `media(_ valori: Double...) -> Double` (0 se nessuno).

# Test 2
```swift
eq("tre", media(1, 2, 6), 3.0)
eq("nessuno", media(), 0.0)
```

# Suggerimenti 2
1. `valori.isEmpty`
2. Dividi per `Double(valori.count)`.

# Fase 3
Aggiungi `mcd(_ a: Int, _ b: Int) -> Int` ricorsivo (Euclide).

# Test 3
```swift
eq("12 e 18", mcd(12, 18), 6)
eq("17 e 5", mcd(17, 5), 1)
eq("con 0", mcd(7, 0), 7)
```

# Suggerimenti 3
1. Caso base `b == 0`.
2. `return mcd(b, a % b)`

# Suggerimenti
1. Un valore predefinito.
2. Il contrario: `(gradi - 32) * 5 / 9`.

# Soluzione
```swift
func converti(_ gradi: Double, verso: String = "F") -> Double {
    return verso == "F" ? gradi * 9 / 5 + 32 : (gradi - 32) * 5 / 9
}

func media(_ valori: Double...) -> Double {
    if valori.isEmpty { return 0 }
    var s = 0.0
    for v in valori { s += v }
    return s / Double(valori.count)
}

func mcd(_ a: Int, _ b: Int) -> Int {
    if b == 0 { return a }
    return mcd(b, a % b)
}
```
