---
title: "Togliere e inserire"
type: code
xp: 25
---

# Spiegazione
```swift
lista.insert(x, at: 0)     // inserisce in testa
lista.remove(at: 0)        // toglie il primo e lo restituisce
lista.removeFirst()        // uguale
lista[1] = y               // sostituisce
```

# Esempio
```swift
var c = ["Ada", "Bob"]
c.insert("Zoe", at: 0)
print(c)
```

# Esercizio
Completa `turno(_ coda: inout [String], _ nuovo: String)`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce.

# Codice
```swift
func turno(_ coda: inout [String], _ nuovo: String) -> String {
    // scrivi qui
    return ""
}
```

# Test
```swift
var c = ["Ada", "Bob"]
eq("esce il primo", turno(&c, "Cid"), "Ada")
eq("coda", c, ["Bob", "Cid"])
```

# Suggerimenti
1. `coda.append(nuovo)`
2. `removeFirst()` restituisce l'elemento tolto.

# Soluzione
```swift
func turno(_ coda: inout [String], _ nuovo: String) -> String {
    coda.append(nuovo)
    return coda.removeFirst()
}
```
