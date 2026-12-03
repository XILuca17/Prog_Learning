---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per funzioni.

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
Scrivi `converti(gradi: Double, verso: Char = 'F'): Double`: `'F'` da Celsius a Fahrenheit, `'C'` il contrario.

# Test 1
```kotlin
eq("37", converti(37.0), 98.6)
eq("212 F", converti(212.0, 'C'), 100.0)
```

# Suggerimenti 1
1. Un parametro predefinito.
2. Il contrario: `(gradi - 32) * 5 / 9`.

# Fase 2
Aggiungi `media(vararg valori: Double): Double` (0 se nessuno).

# Test 2
```kotlin
eq("tre", media(1.0, 2.0, 6.0), 3.0)
eq("nessuno", media(), 0.0)
```

# Suggerimenti 2
1. `valori.isEmpty()`
2. Somma e dividi per `valori.size`.

# Fase 3
Aggiungi `mcd(a: Int, b: Int): Int` ricorsivo (Euclide).

# Test 3
```kotlin
eq("12 e 18", mcd(12, 18), 6)
eq("17 e 5", mcd(17, 5), 1)
eq("con 0", mcd(7, 0), 7)
```

# Suggerimenti 3
1. Caso base `b == 0`.
2. `mcd(b, a % b)`

# Suggerimenti
1. Un parametro predefinito.
2. Il contrario: `(gradi - 32) * 5 / 9`.

# Soluzione
```kotlin
fun converti(gradi: Double, verso: Char = 'F'): Double {
    return if (verso == 'F') gradi * 9 / 5 + 32 else (gradi - 32) * 5 / 9
}

fun media(vararg valori: Double): Double {
    if (valori.isEmpty()) return 0.0
    var s = 0.0
    for (v in valori) s += v
    return s / valori.size
}

fun mcd(a: Int, b: Int): Int = if (b == 0) a else mcd(b, a % b)
```
