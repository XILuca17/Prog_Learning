---
title: "Errori: throws e do/catch"
type: code
xp: 25
---

# Spiegazione
Una funzione che può fallire si marca `throws` e lancia un errore con `throw`. Gli errori sono di solito un `enum` che adotta `Error`. Chi la chiama usa `try` dentro un `do`/`catch`, oppure `try?` che trasforma l'errore in `nil`:

```swift
enum ErroreBanca: Error {
    case saldoInsufficiente
}

func preleva(_ saldo: Int, _ x: Int) throws -> Int {
    if x > saldo { throw ErroreBanca.saldoInsufficiente }
    return saldo - x
}

do {
    let s = try preleva(10, 50)
} catch {
    print("errore!")
}
let s = try? preleva(10, 50)   // nil
```

# Esempio
```swift
enum E: Error { case male }
func f() throws -> Int { throw E.male }
print((try? f()) ?? -1)
```

# Esercizio
Crea `enum ErroreBanca: Error` con il caso `saldoInsufficiente`, la funzione `preleva(_ saldo: Int, _ importo: Int) throws -> Int`, e `prelevaOZero(_ saldo: Int, _ importo: Int) -> Int` che usa `try?` e restituisce 0 in caso di errore.

# Codice
```swift
// scrivi qui l'errore e le funzioni
```

# Test
```swift
eq("prelievo", try! preleva(100, 30), 70)
var preso = false
do {
    _ = try preleva(10, 50)
} catch ErroreBanca.saldoInsufficiente {
    preso = true
} catch {
}
check("errore", preso, "serve throw ErroreBanca.saldoInsufficiente")
eq("o zero", prelevaOZero(10, 50), 0)
eq("ok", prelevaOZero(10, 4), 6)
```

# Suggerimenti
1. `throw ErroreBanca.saldoInsufficiente`
2. `(try? preleva(saldo, importo)) ?? 0`

# Soluzione
```swift
enum ErroreBanca: Error {
    case saldoInsufficiente
}

func preleva(_ saldo: Int, _ importo: Int) throws -> Int {
    if importo > saldo {
        throw ErroreBanca.saldoInsufficiente
    }
    return saldo - importo
}

func prelevaOZero(_ saldo: Int, _ importo: Int) -> Int {
    return (try? preleva(saldo, importo)) ?? 0
}
```
