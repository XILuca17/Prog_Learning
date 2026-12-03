---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti.

# Esempio
```swift
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```swift
// scrivi qui le funzioni
```

# Fase 1
Scrivi `totale(_ prezzo: Int, _ quantita: Int) -> Int`.

# Test 1
```swift
eq("totale", totale(12, 5), 60)
```

# Suggerimenti 1
1. `return prezzo * quantita`
2. Ricorda i `_` davanti ai parametri.

# Fase 2
Aggiungi `scontato(_ prezzo: Int, _ sconto: Int) -> Double` (sconto in percentuale).

# Test 2
```swift
eq("20%", scontato(50, 20), 40.0)
eq("15%", scontato(10, 15), 8.5)
```

# Suggerimenti 2
1. `Double(prezzo * (100 - sconto)) / 100`
2. Converti prima di dividere.

# Fase 3
Aggiungi `scontrino(_ quantita: Int, _ prezzo: Int) -> String` → `"5 pozioni x 12 = 60"`.

# Test 3
```swift
eq("scontrino", scontrino(5, 12), "5 pozioni x 12 = 60")
```

# Suggerimenti 3
1. Usa l'interpolazione.
2. Riusa `totale`.

# Suggerimenti
1. `return prezzo * quantita`
2. Ricorda i `_` davanti ai parametri.

# Soluzione
```swift
func totale(_ prezzo: Int, _ quantita: Int) -> Int {
    return prezzo * quantita
}

func scontato(_ prezzo: Int, _ sconto: Int) -> Double {
    return Double(prezzo * (100 - sconto)) / 100
}

func scontrino(_ quantita: Int, _ prezzo: Int) -> String {
    return "\(quantita) pozioni x \(prezzo) = \(totale(prezzo, quantita))"
}
```
