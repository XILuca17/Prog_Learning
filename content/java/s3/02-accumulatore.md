---
title: "Accumulare un risultato"
type: code
xp: 25
---

# Spiegazione
```java
int totale = 0;
for (int i = 1; i <= 3; i++) totale += i;   // 6
```

# Esempio
```java
long p = 1;
for (int i = 1; i <= 10; i++) p *= i;
System.out.println(p);
```

# Esercizio
Nella classe `Cicli` completa `sommaPari(int n)`: la somma dei pari da 2 a n.

# Codice
```java
class Cicli {
    static int sommaPari(int n) {
        // scrivi qui
        return -1;
    }
}
```

# Test
```java
eq("fino a 10", Cicli.sommaPari(10), 30);
eq("fino a 7", Cicli.sommaPari(7), 12);
eq("fino a 1", Cicli.sommaPari(1), 0);
```

# Suggerimenti
1. Parti da `totale = 0` e da `i = 2`.
2. Il passo è `i += 2`.

# Soluzione
```java
class Cicli {
    static int sommaPari(int n) {
        int totale = 0;
        for (int i = 2; i <= n; i += 2) totale += i;
        return totale;
    }
}
```
