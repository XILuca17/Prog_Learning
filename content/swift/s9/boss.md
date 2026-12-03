---
title: "Boss: lo zoo polimorfico"
type: boss
xp: 120
---

# Spiegazione
Nello zoo ogni animale fa a modo suo.

# Esempio
```swift
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```swift
// scrivi qui il protocollo, i tipi e le funzioni
```

# Fase 1
Crea il protocollo `Animale` con `var nome: String { get }` e `func verso() -> String`, un'`extension Animale` con `func presentati() -> String` → `"NOME fa VERSO"`, e le struct `Gatto` (`"miao"`) e `Cane` (`"bau"`).

# Test 1
```swift
eq("gatto", Gatto(nome: "Micio").presentati(), "Micio fa miao")
let an: Animale = Cane(nome: "Fido")
eq("cane", an.verso(), "bau")
```

# Suggerimenti 1
1. Le struct hanno `let nome: String`.
2. Un'estensione di un protocollo dà un metodo a tutti.

# Fase 2
Crea `enum ErroreZoo: Error` con `sconosciuto(String)` e `crea(_ tipo: String, _ nome: String) throws -> Animale`: `"gatto"` o `"cane"`, altrimenti lancia l'errore.

# Test 2
```swift
eq("crea", try! crea("gatto", "Tom").presentati(), "Tom fa miao")
check("sconosciuto", (try? crea("pesce", "Nemo")) == nil, "per un tipo sconosciuto serve un errore")
```

# Suggerimenti 2
1. Uno `switch` con `default: throw ErroreZoo.sconosciuto(tipo)`.
2. Ricorda `throws` nella firma.

# Fase 3
Aggiungi `creaTutti(_ tipi: [String]) -> [Animale]`: crea gli animali (nomi `"A1"`, `"A2"`…, numerati solo quelli validi) saltando i tipi sconosciuti.

# Test 3
```swift
let z = creaTutti(["gatto", "pesce", "cane"])
eq("quanti", z.count, 2)
eq("secondo", z[1].presentati(), "A2 fa bau")
```

# Suggerimenti 3
1. `if let a = try? crea(t, "A\(r.count + 1)")`
2. Aggiungi solo quelli riusciti.

# Suggerimenti
1. Le struct hanno `let nome: String`.
2. Un'estensione di un protocollo dà un metodo a tutti.

# Soluzione
```swift
protocol Animale {
    var nome: String { get }
    func verso() -> String
}

extension Animale {
    func presentati() -> String { "\(nome) fa \(verso())" }
}

struct Gatto: Animale {
    let nome: String
    func verso() -> String { "miao" }
}

struct Cane: Animale {
    let nome: String
    func verso() -> String { "bau" }
}

enum ErroreZoo: Error {
    case sconosciuto(String)
}

func crea(_ tipo: String, _ nome: String) throws -> Animale {
    switch tipo {
    case "gatto":
        return Gatto(nome: nome)
    case "cane":
        return Cane(nome: nome)
    default:
        throw ErroreZoo.sconosciuto(tipo)
    }
}

func creaTutti(_ tipi: [String]) -> [Animale] {
    var r: [Animale] = []
    for t in tipi {
        if let a = try? crea(t, "A\(r.count + 1)") {
            r.append(a)
        }
    }
    return r
}
```
