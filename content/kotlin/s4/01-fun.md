---
title: "Scrivere una funzione"
type: code
xp: 25
---

# Spiegazione
Una funzione dichiara i parametri con il loro tipo e, dopo i `:`, il tipo del risultato:

```kotlin
fun area(base: Int, altezza: Int): Int {
    return base * altezza
}
```

# Esempio
```kotlin
fun saluta(nome: String): String {
    return "Ciao, $nome!"
}
```

# Esercizio
Scrivi `perimetro(base: Int, altezza: Int): Int`.

# Codice
```kotlin
// scrivi qui le funzioni
```

# Test
```kotlin
eq("3x4", perimetro(3, 4), 14)
eq("1x1", perimetro(1, 1), 4)
```

# Suggerimenti
1. `fun perimetro(base: Int, altezza: Int): Int { ... }`
2. `return 2 * (base + altezza)`

# Soluzione
```kotlin
fun perimetro(base: Int, altezza: Int): Int {
    return 2 * (base + altezza)
}
```
