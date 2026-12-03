---
title: "Proteggere i dati: private set e init"
type: code
xp: 25
---

# Spiegazione
Con `private set` una proprietà si legge da fuori ma si cambia solo dentro la classe. Il blocco `init` viene eseguito alla creazione; `require` lancia un errore se una condizione è falsa:

```kotlin
class Conto(saldoIniziale: Int) {
    var saldo = saldoIniziale
        private set

    init {
        require(saldoIniziale >= 0) { "saldo negativo" }
    }
}
```

# Esempio
```kotlin
class Moneta(val valore: Int) {
    init { require(valore > 0) }
}
```

# Esercizio
Crea la classe `Eroe(val nome: String)` con `vita` (parte da 100, `private set`) e i metodi `colpito(danno: Int)` (minimo 0) e `cura(n: Int)` (massimo 100).

# Codice
```kotlin
class Eroe(val nome: String) {
    // scrivi qui
}
```

# Test
```kotlin
val e = Eroe("Ada")
e.colpito(30)
eq("colpo", e.vita, 70)
e.cura(50)
eq("massimo 100", e.vita, 100)
e.colpito(500)
eq("minimo 0", e.vita, 0)
```

# Suggerimenti
1. `var vita = 100` e sotto, indentato, `private set`.
2. `maxOf` e `minOf` tengono i limiti.

# Soluzione
```kotlin
class Eroe(val nome: String) {
    var vita = 100
        private set

    fun colpito(danno: Int) {
        vita = maxOf(vita - danno, 0)
    }

    fun cura(n: Int) {
        vita = minOf(vita + n, 100)
    }
}
```
