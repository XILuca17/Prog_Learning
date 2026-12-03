---
title: "Scrivere un metodo"
type: code
xp: 25
---

# Spiegazione
Un metodo dichiara il tipo del risultato (`void` se non restituisce niente), il nome e i parametri:

```java
static int area(int base, int altezza) {
    return base * altezza;
}
```

I parametri di tipo primitivo (`int`, `double`…) sono **copie**.

# Esempio
```java
static int doppio(int n) { return n * 2; }
```

# Esercizio
Nella classe `Geo` scrivi `static int perimetro(int base, int altezza)`.

# Codice
```java
class Geo {
    // scrivi qui il metodo perimetro
}
```

# Test
```java
eq("3x4", Geo.perimetro(3, 4), 14);
eq("1x1", Geo.perimetro(1, 1), 4);
```

# Suggerimenti
1. `static int perimetro(int base, int altezza) { ... }`
2. `return 2 * (base + altezza);`

# Soluzione
```java
class Geo {
    static int perimetro(int base, int altezza) {
        return 2 * (base + altezza);
    }
}
```
