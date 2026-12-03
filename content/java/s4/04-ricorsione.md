---
title: "Ricorsione"
type: code
xp: 25
---

# Spiegazione
Un metodo **ricorsivo** chiama sé stesso su un problema più piccolo, fino a un caso base:

```java
static int fattoriale(int n) {
    if (n <= 1) return 1;
    return n * fattoriale(n - 1);
}
```

# Esempio
```java
static int somma(int n) { return n == 0 ? 0 : n + somma(n - 1); }
```

# Esercizio
Nella classe `Ric` scrivi `static int potenza(int b, int e)` e `static int fib(int n)` in modo ricorsivo.

# Codice
```java
class Ric {
    static int potenza(int b, int e) {
        // scrivi qui
        return 0;
    }

    static int fib(int n) {
        // scrivi qui
        return -1;
    }
}
```

# Test
```java
eq("2^10", Ric.potenza(2, 10), 1024);
eq("3^0", Ric.potenza(3, 0), 1);
eq("fib 10", Ric.fib(10), 55);
eq("fib 0", Ric.fib(0), 0);
```

# Suggerimenti
1. `potenza`: caso base `e == 0`.
2. `fib`: casi base `n < 2`.

# Soluzione
```java
class Ric {
    static int potenza(int b, int e) {
        if (e == 0) return 1;
        return b * potenza(b, e - 1);
    }

    static int fib(int n) {
        if (n < 2) return n;
        return fib(n - 1) + fib(n - 2);
    }
}
```
