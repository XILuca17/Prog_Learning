---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti.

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
Scrivi `totale(prezzo: Int, quantita: Int): Int`.

# Test 1
```kotlin
eq("totale", totale(12, 5), 60)
```

# Suggerimenti 1
1. `return prezzo * quantita`
2. Oppure `= prezzo * quantita`.

# Fase 2
Aggiungi `scontato(prezzo: Int, sconto: Int): Double` (sconto in percentuale).

# Test 2
```kotlin
eq("20%", scontato(50, 20), 40.0)
eq("15%", scontato(10, 15), 8.5)
```

# Suggerimenti 2
1. `prezzo * (100 - sconto) / 100.0`
2. `100.0` dà la virgola.

# Fase 3
Aggiungi `scontrino(quantita: Int, prezzo: Int): String` → `"5 pozioni x 12 = 60"`.

# Test 3
```kotlin
eq("scontrino", scontrino(5, 12), "5 pozioni x 12 = 60")
```

# Suggerimenti 3
1. Usa un template.
2. Riusa `totale`.

# Suggerimenti
1. `return prezzo * quantita`
2. Oppure `= prezzo * quantita`.

# Soluzione
```kotlin
fun totale(prezzo: Int, quantita: Int): Int {
    return prezzo * quantita
}

fun scontato(prezzo: Int, sconto: Int): Double {
    return prezzo * (100 - sconto) / 100.0
}

fun scontrino(quantita: Int, prezzo: Int): String {
    return "$quantita pozioni x $prezzo = ${totale(prezzo, quantita)}"
}
```
