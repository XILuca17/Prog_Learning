---
title: "Costanti con nome: enum class"
type: code
xp: 25
---

# Spiegazione
Una `enum class` ha un numero fisso di valori. Può avere proprietà e metodi; `entries` li elenca e `ordinal` dà la posizione:

```kotlin
enum class Direzione { NORD, EST, SUD, OVEST }

val d = Direzione.EST
Direzione.entries[(d.ordinal + 1) % 4]   // SUD
```

# Esempio
```kotlin
enum class Semaforo { ROSSO, GIALLO, VERDE }

fun main() {
    println(Semaforo.VERDE.ordinal)
}
```

# Esercizio
Crea `enum class Direzione { NORD, EST, SUD, OVEST }` con i metodi `destra()` e `opposta()`.

# Codice
```kotlin
enum class Direzione {
    NORD, EST, SUD, OVEST;

    // scrivi qui i metodi
}
```

# Test
```kotlin
eq("nord → est", Direzione.NORD.destra(), Direzione.EST)
eq("ovest → nord", Direzione.OVEST.destra(), Direzione.NORD)
eq("opposta", Direzione.EST.opposta(), Direzione.OVEST)
```

# Suggerimenti
1. Dopo l'elenco dei valori serve un `;` prima dei metodi.
2. `entries[(ordinal + 1) % 4]`

# Soluzione
```kotlin
enum class Direzione {
    NORD, EST, SUD, OVEST;

    fun destra() = entries[(ordinal + 1) % 4]

    fun opposta() = entries[(ordinal + 2) % 4]
}
```
