---
title: "La classe Arrays"
type: code
xp: 25
---

# Spiegazione
`java.util.Arrays` ha metodi pronti per gli array:

```java
import java.util.*;

int[] v = {5, 2, 9};
Arrays.sort(v);                  // {2, 5, 9}
Arrays.toString(v)               // "[2, 5, 9]"
int[] c = Arrays.copyOf(v, 2);   // {2, 5}
```

# Esempio
```java
int[] v = {3, 1, 2};
Arrays.sort(v);
System.out.println(Arrays.toString(v));
```

# Esercizio
Nella classe `Arr` completa `podio(int[] punteggi)`: un **nuovo** array con i 3 punteggi più alti dal più alto (senza modificare l'originale).

# Codice
```java
import java.util.*;

class Arr {
    static int[] podio(int[] punteggi) {
        // scrivi qui
        return punteggi;
    }
}
```

# Test
```java
int[] p = {40, 90, 10, 70, 85};
eq("podio", Arr.podio(p), new int[]{90, 85, 70});
eq("originale", p, new int[]{40, 90, 10, 70, 85});
```

# Suggerimenti
1. Copia con `punteggi.clone()` e ordina la copia.
2. I più alti sono in fondo.

# Soluzione
```java
import java.util.*;

class Arr {
    static int[] podio(int[] punteggi) {
        int[] c = punteggi.clone();
        Arrays.sort(c);
        int n = c.length;
        return new int[]{c[n - 1], c[n - 2], c[n - 3]};
    }
}
```
