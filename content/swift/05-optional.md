---
title: Optional e struct
type: order
xp: 30
---

# Spiegazione
Un **optional** (`Int?`, `String?`) è un valore che potrebbe mancare (`nil`). Per usarlo in sicurezza si "scarta":

```swift
if let n = Int("42") {      // Int("ciao") darebbe nil
    print(n + 1)
}
let nome: String? = nil
print(nome ?? "anonimo")    // ?? = valore di riserva
```

Uno **struct** raggruppa dati e funzioni. I metodi che modificano lo struct sono marcati `mutating`:

```swift
struct Contatore {
    var valore = 0
    mutating func incrementa() { valore += 1 }
}
```

# Esempio
```swift
struct Punto { var x: Int; var y: Int }
var p = Punto(x: 1, y: 2)
p.x = 5
```

# Esercizio
Riordina le righe dello struct `Salvadanaio`: `inserisci(_:)` aggiunge monete; `rompi()` restituisce il totale e svuota il salvadanaio, ma se è vuoto restituisce `nil`.

# Codice
```swift
struct Salvadanaio {
    var monete = 0
    mutating func inserisci(_ n: Int) {
        monete += n
    }
    mutating func rompi() -> Int? {
        if monete == 0 { return nil }
        let totale = monete
        monete = 0
        return totale
    }
}
```

# Test
```swift
var s = Salvadanaio()
eq("vuoto: nil", s.rompi(), nil)
s.inserisci(5)
s.inserisci(7)
eq("rompi: 12", s.rompi(), 12)
eq("di nuovo vuoto", s.monete, 0)
```

# Suggerimenti
1. Lo struct inizia con il campo `monete`.
2. In `rompi`, il controllo del caso vuoto viene per primo; poi salvi il totale **prima** di azzerare.
3. Ogni funzione si chiude con la sua `}` e l'ultima riga chiude lo struct.

# Soluzione
```swift
struct Salvadanaio {
    var monete = 0
    mutating func inserisci(_ n: Int) {
        monete += n
    }
    mutating func rompi() -> Int? {
        if monete == 0 { return nil }
        let totale = monete
        monete = 0
        return totale
    }
}
```
