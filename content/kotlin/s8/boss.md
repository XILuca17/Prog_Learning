---
title: "Boss: l'arena degli oggetti"
type: boss
xp: 120
---

# Spiegazione
Nell'arena combattono oggetti.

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
// scrivi qui la classe Combattente e la funzione duello
```

# Fase 1
Crea la classe `Combattente(val nome: String, vita: Int, val forza: Int)` con la proprietà `vita` (`private set`), e i metodi `vivo()` e `subisci(d: Int)` (vita minima 0).

# Test 1
```kotlin
val c = Combattente("A", 30, 10)
c.subisci(12)
eq("vita", c.vita, 18)
c.subisci(100)
eq("minimo 0", c.vita, 0)
eq("sconfitto", c.vivo(), false)
```

# Suggerimenti 1
1. `var vita = vita` dentro la classe, con `private set`.
2. `vita = maxOf(vita - d, 0)`

# Fase 2
Aggiungi `colpisci(altro: Combattente)` e `toString()` → `"A: 30 PV"`.

# Test 2
```kotlin
val a = Combattente("A", 30, 10)
val b = Combattente("B", 15, 4)
a.colpisci(b)
eq("colpo", b.vita, 5)
eq("toString", a.toString(), "A: 30 PV")
```

# Suggerimenti 2
1. `altro.subisci(forza)`
2. `override fun toString()`

# Fase 3
Scrivi la funzione `duello(a: Combattente, b: Combattente): String`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore.

# Test 3
```kotlin
eq("duello", duello(Combattente("Ada", 20, 8), Combattente("Bob", 30, 5)), "Ada")
```

# Suggerimenti 3
1. `while (a.vivo() && b.vivo())`
2. b risponde solo se è vivo.

# Suggerimenti
1. `var vita = vita` dentro la classe, con `private set`.
2. `vita = maxOf(vita - d, 0)`

# Soluzione
```kotlin
class Combattente(val nome: String, vita: Int, val forza: Int) {
    var vita = vita
        private set

    fun vivo() = vita > 0

    fun subisci(d: Int) {
        vita = maxOf(vita - d, 0)
    }

    fun colpisci(altro: Combattente) {
        altro.subisci(forza)
    }

    override fun toString() = "$nome: $vita PV"
}

fun duello(a: Combattente, b: Combattente): String {
    while (a.vivo() && b.vivo()) {
        a.colpisci(b)
        if (b.vivo()) b.colpisci(a)
    }
    return if (a.vivo()) a.nome else b.nome
}
```
