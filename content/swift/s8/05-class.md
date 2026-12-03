---
title: "Classi e riferimenti"
type: code
xp: 25
---

# Spiegazione
Una `class` somiglia a una struct, ma ha due differenze importanti:

- serve scrivere l'`init`
- è un **riferimento**: copiarla non crea un nuovo oggetto, entrambe le variabili indicano lo stesso!

```swift
class Forziere {
    var oro: Int
    init(oro: Int) { self.oro = oro }
}
let a = Forziere(oro: 10)
let b = a
b.oro = 99     // anche a.oro ora è 99
```

Con una struct, invece, `b` sarebbe una **copia**.

# Esempio
```swift
struct S { var n = 0 }
class C { var n = 0 }
var s1 = S()
var s2 = s1
s2.n = 5
let c1 = C()
let c2 = c1
c2.n = 5
print(s1.n, c1.n)
```

# Esercizio
Crea la classe `Squadra` con `var membri: [String]` (parte vuota, `init()` senza parametri) e il metodo `aggiungi(_ nome: String)`. Poi la funzione `iscrivi(_ s: Squadra, _ nome: String)` che chiama `aggiungi`: siccome è una classe, la modifica si vedrà fuori.

# Codice
```swift
// scrivi qui la classe Squadra e la funzione iscrivi
```

# Test
```swift
let sq = Squadra()
let stessa = sq
iscrivi(sq, "Ada")
stessa.aggiungi("Bob")
eq("membri", sq.membri, ["Ada", "Bob"])
check("stesso oggetto", sq === stessa, "le due variabili indicano lo stesso oggetto")
```

# Suggerimenti
1. `class Squadra { var membri: [String]; init() { membri = [] } ... }`
2. Nelle classi i metodi non servono `mutating`.

# Soluzione
```swift
class Squadra {
    var membri: [String]

    init() {
        membri = []
    }

    func aggiungi(_ nome: String) {
        membri.append(nome)
    }
}

func iscrivi(_ s: Squadra, _ nome: String) {
    s.aggiungi(nome)
}
```
