---
title: "Ricorsione"
type: code
xp: 25
---

# Spiegazione
Una funzione **ricorsiva** chiama sé stessa su un problema più piccolo, fino a un caso base:

```swift
func fattoriale(_ n: Int) -> Int {
    if n <= 1 { return 1 }
    return n * fattoriale(n - 1)
}
```

# Esempio
```swift
func somma(_ n: Int) -> Int {
    return n == 0 ? 0 : n + somma(n - 1)
}
```

# Esercizio
Scrivi in modo ricorsivo `potenza(_ b: Int, _ e: Int) -> Int` e `fib(_ n: Int) -> Int`.

# Codice
```swift
func potenza(_ b: Int, _ e: Int) -> Int {
    // scrivi qui
    return 0
}

func fib(_ n: Int) -> Int {
    // scrivi qui
    return -1
}
```

# Test
```swift
eq("2^10", potenza(2, 10), 1024)
eq("3^0", potenza(3, 0), 1)
eq("fib 10", fib(10), 55)
eq("fib 0", fib(0), 0)
```

# Suggerimenti
1. `potenza`: caso base `e == 0`.
2. `fib`: casi base `n < 2`.

# Soluzione
```swift
func potenza(_ b: Int, _ e: Int) -> Int {
    if e == 0 { return 1 }
    return b * potenza(b, e - 1)
}

func fib(_ n: Int) -> Int {
    if n < 2 { return n }
    return fib(n - 1) + fib(n - 2)
}
```
