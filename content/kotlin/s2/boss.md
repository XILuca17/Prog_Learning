---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi rispetta le regole.

# Esempio
```kotlin
fun main() {
    // scrivi qui
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```kotlin
// scrivi qui le funzioni
```

# Fase 1
Scrivi `pedaggio(eta: Int): Int` con un `when`: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.

# Test 1
```kotlin
eq("bambino", pedaggio(6), 0)
eq("adulto", pedaggio(30), 5)
eq("10 anni", pedaggio(10), 5)
eq("anziano", pedaggio(70), 2)
```

# Suggerimenti 1
1. `when { eta < 10 -> 0 ... }`
2. Attenzione ai confini.

# Fase 2
Aggiungi `puoPassare(eta: Int, monete: Int): Boolean`.

# Test 2
```kotlin
eq("bastano", puoPassare(30, 5), true)
eq("non bastano", puoPassare(30, 4), false)
```

# Suggerimenti 2
1. `monete >= pedaggio(eta)`
2. Riusa `pedaggio`.

# Fase 3
Aggiungi `messaggio(eta: Int, monete: Int): String`: `"Passa pure"` oppure `"Ti mancano N monete"`.

# Test 3
```kotlin
eq("passa", messaggio(30, 9), "Passa pure")
eq("mancano", messaggio(30, 2), "Ti mancano 3 monete")
```

# Suggerimenti 3
1. Un `if` come espressione.
2. `"Ti mancano ${pedaggio(eta) - monete} monete"`

# Suggerimenti
1. `when { eta < 10 -> 0 ... }`
2. Attenzione ai confini.

# Soluzione
```kotlin
fun pedaggio(eta: Int): Int {
    return when {
        eta < 10 -> 0
        eta >= 65 -> 2
        else -> 5
    }
}

fun puoPassare(eta: Int, monete: Int): Boolean {
    return monete >= pedaggio(eta)
}

fun messaggio(eta: Int, monete: Int): String {
    return if (puoPassare(eta, monete)) "Passa pure" else "Ti mancano ${pedaggio(eta) - monete} monete"
}
```
