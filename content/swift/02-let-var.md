---
title: let, var e tipi
type: predict
xp: 20
---

# Spiegazione
- `let` dichiara una **costante** (non cambia)
- `var` dichiara una **variabile** (può cambiare)

Swift deduce il tipo, ma è molto severo: **non mescola** tipi diversi da solo. `Int` e `Double` non si sommano senza conversione:

```swift
let a = 5        // Int
let b = 2.5      // Double
let c = Double(a) + b   // 7.5
```

La divisione tra `Int` è intera. Gli intervalli: `1...3` (3 incluso), `1..<3` (3 escluso).

# Esempio
```swift
var energia = 10
energia -= 3
print(energia, energia / 2, Double(energia) / 2)   // 7 3 3.5
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```swift
var x = 11
let y = 4
print(x / y, x % y)
x += y
print(x)
print(Double(x) / 2)
var totale = 0
for i in 1..<4 {
    totale += i * i
}
print(totale)
print("swift".uppercased(), "swift".count)
```

# Suggerimenti
1. 11 / 4 tra interi fa 2, con resto 3. `print` con più valori li separa con uno spazio.
2. Dopo `x += y` x vale 15; come Double diviso 2 fa 7.5.
3. `1..<4` è 1, 2, 3: somma dei quadrati 1 + 4 + 9.

# Soluzione
```
2 3
15
7.5
14
SWIFT 5
```
