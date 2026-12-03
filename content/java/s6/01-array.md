---
title: "Array"
type: code
xp: 25
---

# Spiegazione
Un **array** ha una lunghezza fissa e gli indici partono da 0:

```java
int[] voti = {7, 9, 6};
voti[0]         // 7
voti.length     // 3 (senza parentesi!)
int[] vuoti = new int[5];   // cinque zeri
```

# Esempio
```java
int[] n = {4, 8, 15};
System.out.println(n[1] + n[2]);
```

# Esercizio
Nella classe `Arr` completa `ultimo(int[] v)`: l'ultimo elemento, oppure -1 se l'array è vuoto.

# Codice
```java
class Arr {
    static int ultimo(int[] v) {
        // scrivi qui
        return 0;
    }
}
```

# Test
```java
eq("tre", Arr.ultimo(new int[]{4, 8, 15}), 15);
eq("vuoto", Arr.ultimo(new int[0]), -1);
```

# Suggerimenti
1. `v.length == 0`
2. L'ultimo è `v[v.length - 1]`.

# Soluzione
```java
class Arr {
    static int ultimo(int[] v) {
        if (v.length == 0) return -1;
        return v[v.length - 1];
    }
}
```
