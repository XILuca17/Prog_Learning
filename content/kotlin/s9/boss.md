---
title: "Boss: lo zoo polimorfico"
type: boss
xp: 120
---

# Spiegazione
Nello zoo ogni animale fa a modo suo.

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
// scrivi qui le classi e le funzioni
```

# Fase 1
Crea la classe astratta `Animale(val nome: String)` con `abstract fun verso(): String` e `fun presentati()` → `"NOME fa VERSO"`, e le figlie `Gatto` (`"miao"`) e `Cane` (`"bau"`).

# Test 1
```kotlin
eq("gatto", Gatto("Micio").presentati(), "Micio fa miao")
val a: Animale = Cane("Fido")
eq("cane", a.verso(), "bau")
```

# Suggerimenti 1
1. `class Gatto(nome: String) : Animale(nome)`
2. `presentati` usa `verso()`.

# Fase 2
Crea l'eccezione `AnimaleSconosciuto(msg: String)` e la funzione `crea(tipo: String, nome: String): Animale`: `"gatto"` o `"cane"`, altrimenti lancia `AnimaleSconosciuto`.

# Test 2
```kotlin
eq("crea", crea("gatto", "Tom").presentati(), "Tom fa miao")
val preso = try {
    crea("pesce", "Nemo")
    false
} catch (e: AnimaleSconosciuto) {
    true
}
check("sconosciuto", preso, "per un tipo sconosciuto serve AnimaleSconosciuto")
```

# Suggerimenti 2
1. Un `when` con `else -> throw AnimaleSconosciuto(tipo)`.
2. `: Exception(msg)`

# Fase 3
Aggiungi `creaTutti(tipi: List<String>): List<Animale>`: crea gli animali (nomi `"A1"`, `"A2"`…, numerati solo quelli validi) saltando i tipi sconosciuti.

# Test 3
```kotlin
val z = creaTutti(listOf("gatto", "pesce", "cane"))
eq("quanti", z.size, 2)
eq("secondo", z[1].presentati(), "A2 fa bau")
```

# Suggerimenti 3
1. Un `try`/`catch` dentro il ciclo.
2. Il nome usa `r.size + 1`.

# Suggerimenti
1. `class Gatto(nome: String) : Animale(nome)`
2. `presentati` usa `verso()`.

# Soluzione
```kotlin
abstract class Animale(val nome: String) {
    abstract fun verso(): String
    fun presentati() = "$nome fa ${verso()}"
}

class Gatto(nome: String) : Animale(nome) {
    override fun verso() = "miao"
}

class Cane(nome: String) : Animale(nome) {
    override fun verso() = "bau"
}

class AnimaleSconosciuto(msg: String) : Exception(msg)

fun crea(tipo: String, nome: String): Animale = when (tipo) {
    "gatto" -> Gatto(nome)
    "cane" -> Cane(nome)
    else -> throw AnimaleSconosciuto(tipo)
}

fun creaTutti(tipi: List<String>): List<Animale> {
    val r = mutableListOf<Animale>()
    for (t in tipi) {
        try {
            r.add(crea(t, "A${r.size + 1}"))
        } catch (e: AnimaleSconosciuto) {
            // saltato
        }
    }
    return r
}
```
