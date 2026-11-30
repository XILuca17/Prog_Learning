---
title: Null safety e classi
type: order
xp: 30
---

# Spiegazione
In Kotlin una variabile normale **non può** essere `null`. Se serve, si aggiunge `?` al tipo: `String?`.

Per usare un valore che può essere null:

- `nome?.length` → la lunghezza, oppure `null` se `nome` è null
- `nome ?: "anonimo"` → l'**operatore Elvis**: se è null usa il valore di riserva

Le **data class** creano classi per contenere dati in una riga:

```kotlin
data class Giocatore(val nome: String, val squadra: String?)
```

# Esempio
```kotlin
val g = Giocatore("Ada", null)
println(g.squadra?.uppercase() ?: "senza squadra")
```

# Esercizio
Riordina le righe: la data class `Utente` ha un nome e un soprannome facoltativo; la funzione `etichetta` restituisce il soprannome se c'è, altrimenti il nome, sempre in maiuscolo.

# Codice
```kotlin
data class Utente(val nome: String, val soprannome: String?)

fun etichetta(u: Utente): String {
    val scelto = u.soprannome ?: u.nome
    return scelto.uppercase()
}
```

# Test
```kotlin
eq("con soprannome", etichetta(Utente("Ada", "Lady")), "LADY")
eq("senza soprannome", etichetta(Utente("Linus", null)), "LINUS")
eq("data class uguali", Utente("A", null), Utente("A", null))
```

# Suggerimenti
1. La data class si dichiara per prima, in una riga.
2. Nella funzione, prima scegli il valore con l'operatore Elvis, poi lo restituisci in maiuscolo.

# Soluzione
```kotlin
data class Utente(val nome: String, val soprannome: String?)

fun etichetta(u: Utente): String {
    val scelto = u.soprannome ?: u.nome
    return scelto.uppercase()
}
```
