---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene.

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
Scrivi `acronimo(frase: String): String`: le iniziali maiuscole.

# Test 1
```kotlin
eq("PNG", acronimo("portable network graphics"), "PNG")
eq("spazi", acronimo("  ciao  mondo "), "CM")
```

# Suggerimenti 1
1. `frase.trim().split(Regex("\\s+"))`
2. `buildString` con `p[0].uppercaseChar()`.

# Fase 2
Aggiungi `palindroma(s: String): Boolean` (ignora spazi e maiuscole).

# Test 2
```kotlin
eq("Anna", palindroma("Anna"), true)
eq("frase", palindroma("I topi non avevano nipoti"), true)
eq("no", palindroma("pixel"), false)
```

# Suggerimenti 2
1. `s.replace(" ", "").lowercase()`
2. Confrontala con `p.reversed()`.

# Fase 3
Aggiungi `censura(frase: String, parola: String): String`: ogni occorrenza diventa tanti `*`.

# Test 3
```kotlin
eq("bug", censura("un bug e un altro bug", "bug"), "un *** e un altro ***")
eq("niente", censura("tutto ok", "bug"), "tutto ok")
```

# Suggerimenti 3
1. `"*".repeat(parola.length)`
2. `frase.replace(parola, ...)`

# Suggerimenti
1. `frase.trim().split(Regex("\\s+"))`
2. `buildString` con `p[0].uppercaseChar()`.

# Soluzione
```kotlin
fun acronimo(frase: String): String {
    return buildString {
        for (p in frase.trim().split(Regex("\\s+"))) {
            if (p.isNotEmpty()) append(p[0].uppercaseChar())
        }
    }
}

fun palindroma(s: String): Boolean {
    val p = s.replace(" ", "").lowercase()
    return p == p.reversed()
}

fun censura(frase: String, parola: String): String {
    return frase.replace(parola, "*".repeat(parola.length))
}
```
