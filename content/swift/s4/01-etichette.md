---
title: "Etichette dei parametri"
type: code
xp: 25
---

# Spiegazione
In Swift i parametri hanno un'**etichetta** che si scrive anche quando chiami la funzione. Si può dare un'etichetta esterna diversa, oppure toglierla con `_`:

```swift
func saluta(nome: String) -> String { "Ciao, \(nome)!" }
saluta(nome: "Ada")

func sposta(da a: Int, verso b: Int) -> Int { b - a }
sposta(da: 3, verso: 10)    // 7
```

# Esempio
```swift
func area(base: Int, altezza: Int) -> Int {
    return base * altezza
}
print(area(base: 3, altezza: 4))
```

# Esercizio
Scrivi `perimetro(base: Int, altezza: Int) -> Int` (con le etichette) e `distanza(da a: Int, a b: Int) -> Int` (la differenza in valore assoluto, `abs`).

# Codice
```swift
// scrivi qui le funzioni
```

# Test
```swift
eq("3x4", perimetro(base: 3, altezza: 4), 14)
eq("distanza", distanza(da: 10, a: 3), 7)
```

# Suggerimenti
1. Le etichette si scrivono anche nella chiamata.
2. Nella firma: etichetta esterna, poi nome interno: `da x: Int`.

# Soluzione
```swift
func perimetro(base: Int, altezza: Int) -> Int {
    return 2 * (base + altezza)
}

func distanza(da x: Int, a y: Int) -> Int {
    return abs(y - x)
}
```
