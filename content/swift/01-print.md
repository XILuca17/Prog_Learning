---
title: print e interpolazione
type: code
xp: 20
---

# Spiegazione
In Swift un programma semplice è una sequenza di istruzioni, senza `main`:

```swift
print("Ciao!")
```

- `print` stampa e va a capo
- niente punto e virgola
- l'**interpolazione** inserisce valori nelle stringhe con `\( )`: `"Ho \(anni) anni"`

# Esempio
```swift
let app = "Meteo"
let versione = 2
print("\(app) versione \(versione)")
print("La prossima sarà la \(versione + 1)")
```

# Esercizio
Crea `let mela = "Gala"` e `let pezzi = 4`, poi stampa:

```output
Ho 4 mele Gala
Il doppio fa 8
```

# Codice
```swift
// scrivi qui

```

# Output atteso
```
Ho 4 mele Gala
Il doppio fa 8
```

# Suggerimenti
1. `print("Ho \(pezzi) mele \(mela)")`
2. Dentro `\( )` puoi scrivere un calcolo: `\(pezzi * 2)`.

# Soluzione
```swift
let mela = "Gala"
let pezzi = 4
print("Ho \(pezzi) mele \(mela)")
print("Il doppio fa \(pezzi * 2)")
```
