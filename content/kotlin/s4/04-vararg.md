---
title: "Quanti argomenti vuoi: vararg"
type: code
xp: 25
---

# Spiegazione
Con `vararg` una funzione accetta **quanti argomenti vuoi**; dentro, sono un array:

```kotlin
fun somma(vararg numeri: Int): Int {
    var t = 0
    for (n in numeri) t += n
    return t
}
somma(1, 2, 3)   // 6
somma()          // 0
```

# Esempio
```kotlin
fun saluta(vararg nomi: String) {
    for (n in nomi) println("Ciao $n")
}
```

# Esercizio
Scrivi `massimo(primo: Int, vararg altri: Int): Int`.

# Codice
```kotlin
// scrivi qui le funzioni
```

# Test
```kotlin
eq("tre numeri", massimo(3, 9, 2), 9)
eq("uno solo", massimo(-4), -4)
```

# Suggerimenti
1. Parti da `var m = primo`.
2. Scorri `altri` con un `for`.

# Soluzione
```kotlin
fun massimo(primo: Int, vararg altri: Int): Int {
    var m = primo
    for (n in altri) {
        if (n > m) m = n
    }
    return m
}
```
