---
title: "Proprietà calcolate"
type: code
xp: 25
---

# Spiegazione
Una **proprietà calcolata** non memorizza un valore: lo calcola ogni volta che la leggi.

```swift
struct Cerchio {
    var raggio: Double
    var diametro: Double { raggio * 2 }
}
Cerchio(raggio: 3).diametro   // 6.0 (senza parentesi!)
```

# Esempio
```swift
struct Temperatura {
    var celsius: Double
    var fahrenheit: Double { celsius * 9 / 5 + 32 }
}
```

# Esercizio
Crea la `struct Oggetto` con `nome`, `prezzo` e `quantita` e la proprietà calcolata `totale`.

# Codice
```swift
// scrivi qui la struct Oggetto
```

# Test
```swift
var o = Oggetto(nome: "pozione", prezzo: 5, quantita: 3)
eq("totale", o.totale, 15)
o.quantita = 10
eq("ricalcolato", o.totale, 50)
```

# Suggerimenti
1. `var totale: Int { prezzo * quantita }`
2. Si legge senza parentesi.

# Soluzione
```swift
struct Oggetto {
    let nome: String
    let prezzo: Int
    var quantita: Int

    var totale: Int {
        prezzo * quantita
    }
}
```
