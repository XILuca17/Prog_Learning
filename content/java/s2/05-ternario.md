---
title: "L'operatore ternario"
type: code
xp: 25
---

# Spiegazione
`condizione ? a : b` vale `a` se la condizione è vera, altrimenti `b`:

```java
int max = a > b ? a : b;
String s = n % 2 == 0 ? "pari" : "dispari";
```

# Esempio
```java
int n = 7;
System.out.println(n % 2 == 0 ? "pari" : "dispari");
```

# Esercizio
Nella classe `Regole` completa `massimo3(int a, int b, int c)` con l'operatore ternario.

# Codice
```java
class Regole {
    static int massimo3(int a, int b, int c) {
        // scrivi qui
        return 0;
    }
}
```

# Test
```java
eq("in mezzo", Regole.massimo3(3, 9, 4), 9);
eq("ultimo", Regole.massimo3(1, 2, 3), 3);
eq("primo", Regole.massimo3(5, 5, -1), 5);
```

# Suggerimenti
1. Prima il massimo tra `a` e `b`.
2. Poi confrontalo con `c`.

# Soluzione
```java
class Regole {
    static int massimo3(int a, int b, int c) {
        int m = a > b ? a : b;
        return m > c ? m : c;
    }
}
```
