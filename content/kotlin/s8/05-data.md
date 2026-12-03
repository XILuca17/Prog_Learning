---
title: "Classi di dati: data class"
type: code
xp: 25
---

# Spiegazione
Una `data class` genera da sola `toString`, `equals` (confronto per valore) e `copy`:

```kotlin
data class Punto(val x: Int, val y: Int)

Punto(3, 4) == Punto(3, 4)    // true
Punto(3, 4).copy(x = 9)       // Punto(x=9, y=4)
val (x, y) = Punto(3, 4)      // destrutturazione
```

# Esempio
```kotlin
data class Gemma(val colore: String, val valore: Int)

fun main() {
    println(Gemma("rubino", 50))
}
```

# Esercizio
Crea la `data class Oggetto(nome: String, prezzo: Int, quantita: Int)` con il metodo `totale()`.

# Codice
```kotlin
// scrivi qui la data class Oggetto
```

# Test
```kotlin
val o = Oggetto("pozione", 5, 3)
eq("totale", o.totale(), 15)
eq("uguaglianza", o, Oggetto("pozione", 5, 3))
eq("copy", o.copy(quantita = 10).totale(), 50)
eq("toString", o.toString(), "Oggetto(nome=pozione, prezzo=5, quantita=3)")
```

# Suggerimenti
1. `data class Oggetto(val nome: String, ...)`
2. Il metodo va tra le `{ }`.

# Soluzione
```kotlin
data class Oggetto(val nome: String, val prezzo: Int, val quantita: Int) {
    fun totale() = prezzo * quantita
}
```
