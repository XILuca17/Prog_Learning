---
title: "Gerarchie chiuse: sealed class"
type: code
xp: 25
---

# Spiegazione
Una `sealed class` ha un insieme **chiuso** di figlie. Con `when` + `is` il compilatore sa che hai coperto tutti i casi e non serve `else`:

```kotlin
sealed class Esito
class Vittoria(val punti: Int) : Esito()
class Sconfitta(val motivo: String) : Esito()

fun descrivi(e: Esito) = when (e) {
    is Vittoria -> "vinto con ${e.punti}"
    is Sconfitta -> "perso: ${e.motivo}"
}
```

Dopo `is`, Kotlin sa già il tipo (*smart cast*).

# Esempio
```kotlin
val x: Any = "ciao"
if (x is String) println(x.length)
```

# Esercizio
Data la `sealed class Mossa` con `Attacco(danno)`, `Cura(punti)` e `Fuga`, scrivi `applica(vita: Int, m: Mossa): Int`: l'attacco toglie il danno, la cura aggiunge i punti, la fuga lascia la vita com'è.

# Codice
```kotlin
sealed class Mossa
class Attacco(val danno: Int) : Mossa()
class Cura(val punti: Int) : Mossa()
class Fuga : Mossa()

// scrivi qui la funzione applica
```

# Test
```kotlin
eq("attacco", applica(50, Attacco(12)), 38)
eq("cura", applica(50, Cura(5)), 55)
eq("fuga", applica(50, Fuga()), 50)
```

# Suggerimenti
1. `when (m) { is Attacco -> ... }`
2. Dentro il caso, `m.danno` funziona da solo.

# Soluzione
```kotlin
sealed class Mossa
class Attacco(val danno: Int) : Mossa()
class Cura(val punti: Int) : Mossa()
class Fuga : Mossa()

fun applica(vita: Int, m: Mossa): Int = when (m) {
    is Attacco -> vita - m.danno
    is Cura -> vita + m.punti
    is Fuga -> vita
}
```
