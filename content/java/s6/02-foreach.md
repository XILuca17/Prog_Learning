---
title: "Scorrere: for-each"
type: code
xp: 25
---

# Spiegazione
Il ciclo **for-each** scorre tutti gli elementi senza indici:

```java
int somma = 0;
for (int v : voti) somma += v;
```

# Esempio
```java
String[] zaino = {"spada", "mappa"};
for (String o : zaino) System.out.println(o);
```

# Esercizio
Nella classe `Arr` completa `media(int[] v)` (0 se vuoto).

# Codice
```java
class Arr {
    static double media(int[] v) {
        // scrivi qui
        return -1;
    }
}
```

# Test
```java
eq("4 voti", Arr.media(new int[]{6, 7, 8, 10}), 7.75);
eq("vuoto", Arr.media(new int[0]), 0.0);
```

# Suggerimenti
1. `for (int x : v) s += x;`
2. Il cast `(double)` per la virgola.

# Soluzione
```java
class Arr {
    static double media(int[] v) {
        if (v.length == 0) return 0;
        int s = 0;
        for (int x : v) s += x;
        return (double) s / v.length;
    }
}
```
