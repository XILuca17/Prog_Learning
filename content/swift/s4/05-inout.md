---
title: "Modificare un argomento: inout"
type: code
xp: 25
---

# Spiegazione
I parametri sono costanti. Con `inout` la funzione può **modificare** la variabile di chi la chiama, che va passata con `&`:

```swift
func raddoppia(_ n: inout Int) {
    n *= 2
}
var oro = 5
raddoppia(&oro)    // oro ora vale 10
```

# Esempio
```swift
func azzera(_ x: inout Int) { x = 0 }
var v = 9
azzera(&v)
print(v)
```

# Esercizio
Scrivi `scambia(_ a: inout Int, _ b: inout Int)` e `colpisci(_ vita: inout Int, danno: Int)` (vita minima 0).

# Codice
```swift
// scrivi qui le funzioni
```

# Test
```swift
var x = 1
var y = 2
scambia(&x, &y)
eq("scambio", [x, y], [2, 1])
var pv = 10
colpisci(&pv, danno: 4)
eq("colpo", pv, 6)
colpisci(&pv, danno: 50)
eq("minimo 0", pv, 0)
```

# Suggerimenti
1. Serve una variabile d'appoggio.
2. `vita = max(vita - danno, 0)`

# Soluzione
```swift
func scambia(_ a: inout Int, _ b: inout Int) {
    let t = a
    a = b
    b = t
}

func colpisci(_ vita: inout Int, danno: Int) {
    vita = max(vita - danno, 0)
}
```
