---
title: "Liste che crescono: ArrayList"
type: code
xp: 25
---

# Spiegazione
Un `ArrayList` cresce e si accorcia. Contiene **oggetti**: per i numeri si usa `Integer` invece di `int`.

```java
List<String> zaino = new ArrayList<>();
zaino.add("spada");
zaino.add("mappa");
zaino.get(0)        // "spada"
zaino.size()        // 2
zaino.remove("mappa");
zaino.contains("spada")   // true
```

# Esempio
```java
List<Integer> n = new ArrayList<>(List.of(1, 2));
n.add(3);
System.out.println(n);
```

# Esercizio
Nella classe `Liste` completa `pari(List<Integer> numeri)`: una nuova lista con i soli pari.

# Codice
```java
import java.util.*;

class Liste {
    static List<Integer> pari(List<Integer> numeri) {
        // scrivi qui
        return null;
    }
}
```

# Test
```java
eq("pari", Liste.pari(List.of(1, 2, 3, 4, 6)), List.of(2, 4, 6));
eq("nessuno", Liste.pari(List.of(1, 3)), List.of());
```

# Suggerimenti
1. `List<Integer> r = new ArrayList<>();`
2. `r.add(n)` se è pari.

# Soluzione
```java
import java.util.*;

class Liste {
    static List<Integer> pari(List<Integer> numeri) {
        List<Integer> r = new ArrayList<>();
        for (int n : numeri) {
            if (n % 2 == 0) r.add(n);
        }
        return r;
    }
}
```
