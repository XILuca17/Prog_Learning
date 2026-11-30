---
title: "Boss: la pizzeria spaziale"
type: boss
xp: 100
---

# Spiegazione
La pizzeria spaziale consegna su tutti i pianeti! Gestisci gli ordini con data class, liste, mappe, lambda e null safety.

- `groupBy { ... }` raggruppa una lista in una mappa
- `sumOf { ... }` somma un valore calcolato per ogni elemento
- `maxByOrNull { ... }` trova il massimo (o `null` se la lista è vuota)
- `mapValues { ... }` trasforma i valori di una mappa

# Esempio
```kotlin
data class P(val nome: String, val prezzo: Int)
val l = listOf(P("a", 3), P("b", 5))
println(l.sumOf { it.prezzo })            // 8
println(l.maxByOrNull { it.prezzo }?.nome) // b
```

# Esercizio
La data class `Ordine(pianeta, pizza, prezzo)` è già pronta. Scrivi la classe `Pizzeria` con:

1. `fun ordina(o: Ordine)`
2. `fun incasso(): Int` → la somma dei prezzi
3. `fun perPianeta(): Map<String, Int>` → quante pizze per pianeta
4. `fun pizzaPiuCara(): String?` → il nome della pizza dell'ordine più caro, `null` se non ci sono ordini
5. `fun consegneVerso(pianeta: String): List<String>` → le pizze per quel pianeta, in ordine alfabetico

# Codice
```kotlin
data class Ordine(val pianeta: String, val pizza: String, val prezzo: Int)

class Pizzeria {
    private val ordini = mutableListOf<Ordine>()
}
```

# Test
```kotlin
val p = Pizzeria()
eq("vuota: nessuna pizza cara", p.pizzaPiuCara(), null)
p.ordina(Ordine("Marte", "Margherita", 8))
p.ordina(Ordine("Giove", "Quattro lune", 15))
p.ordina(Ordine("Marte", "Diavola", 10))
eq("incasso", p.incasso(), 33)
eq("per pianeta", p.perPianeta(), mapOf("Marte" to 2, "Giove" to 1))
eq("più cara", p.pizzaPiuCara(), "Quattro lune")
eq("verso Marte", p.consegneVerso("Marte"), listOf("Diavola", "Margherita"))
eq("verso Saturno", p.consegneVerso("Saturno"), listOf<String>())
```

# Suggerimenti
1. `incasso()` = `ordini.sumOf { it.prezzo }`.
2. `perPianeta()` = `ordini.groupBy { it.pianeta }.mapValues { it.value.size }`.
3. `pizzaPiuCara()` = `ordini.maxByOrNull { it.prezzo }?.pizza`.

# Soluzione
```kotlin
data class Ordine(val pianeta: String, val pizza: String, val prezzo: Int)

class Pizzeria {
    private val ordini = mutableListOf<Ordine>()

    fun ordina(o: Ordine) {
        ordini.add(o)
    }

    fun incasso(): Int = ordini.sumOf { it.prezzo }

    fun perPianeta(): Map<String, Int> = ordini.groupBy { it.pianeta }.mapValues { it.value.size }

    fun pizzaPiuCara(): String? = ordini.maxByOrNull { it.prezzo }?.pizza

    fun consegneVerso(pianeta: String): List<String> =
        ordini.filter { it.pianeta == pianeta }.map { it.pizza }.sorted()
}
```
