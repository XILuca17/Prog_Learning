---
title: "Descrivere un oggetto: toString"
type: code
xp: 25
---

# Spiegazione
`toString()` dice come trasformare l'oggetto in testo: lo usano `println` e i template. Si scrive con `override` perché **ridefinisce** un metodo che tutti gli oggetti hanno.

```kotlin
override fun toString() = "$nome ($vita PV)"
```

# Esempio
```kotlin
class Oro(val n: Int) {
    override fun toString() = "$n oro"
}
```

# Esercizio
Crea la classe `Mostro(nome, livello)` con `toString()` che restituisce ad esempio `Slime (lv 3)`.

# Codice
```kotlin
// scrivi qui la classe Mostro
```

# Test
```kotlin
eq("toString", Mostro("Slime", 3).toString(), "Slime (lv 3)")
eq("template", "${Mostro("Topo", 1)}", "Topo (lv 1)")
```

# Suggerimenti
1. `override fun toString() = ...`
2. Usa un template.

# Soluzione
```kotlin
class Mostro(val nome: String, val livello: Int) {
    override fun toString() = "$nome (lv $livello)"
}
```
