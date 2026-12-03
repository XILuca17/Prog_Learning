---
title: "Lanciare le tue eccezioni"
type: code
xp: 25
---

# Spiegazione
Con `throw` si lancia un'eccezione. Le tue eccezioni sono classi che estendono `Exception`:

```kotlin
class ManaFinito(msg: String) : Exception(msg)

if (costo > mana) throw ManaFinito("mana insufficiente")
```

# Esempio
```kotlin
try {
    throw IllegalArgumentException("età negativa")
} catch (e: IllegalArgumentException) {
    println(e.message)
}
```

# Esercizio
Crea l'eccezione `SaldoInsufficiente(msg: String)` e la funzione `preleva(saldo: Int, importo: Int): Int`: il nuovo saldo, oppure lancia `SaldoInsufficiente("saldo insufficiente")`.

# Codice
```kotlin
// scrivi qui l'eccezione e la funzione preleva
```

# Test
```kotlin
eq("prelievo", preleva(100, 30), 70)
val msg = try {
    preleva(10, 50)
    null
} catch (e: SaldoInsufficiente) {
    e.message
}
eq("errore", msg, "saldo insufficiente")
```

# Suggerimenti
1. `class SaldoInsufficiente(msg: String) : Exception(msg)`
2. `throw SaldoInsufficiente("saldo insufficiente")`

# Soluzione
```kotlin
class SaldoInsufficiente(msg: String) : Exception(msg)

fun preleva(saldo: Int, importo: Int): Int {
    if (importo > saldo) throw SaldoInsufficiente("saldo insufficiente")
    return saldo - importo
}
```
