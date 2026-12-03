---
title: "Scorrere una mappa: TreeMap"
type: code
xp: 25
---

# Spiegazione
Una `HashMap` non ha un ordine preciso. Una `TreeMap` tiene le chiavi **ordinate**. Si scorre con `entrySet()`:

```java
Map<String, Integer> voti = new TreeMap<>(Map.of("Zoe", 7, "Ada", 9));
for (Map.Entry<String, Integer> e : voti.entrySet()) {
    System.out.println(e.getKey() + ": " + e.getValue());   // Ada prima di Zoe
}
```

# Esempio
```java
Map<String, Integer> m = new TreeMap<>(Map.of("b", 2, "a", 1));
System.out.println(m);
```

# Esercizio
Nella classe `Mappe` completa `promossi(Map<String, Integer> voti)`: la lista dei nomi con voto almeno 6, in ordine alfabetico.

# Codice
```java
import java.util.*;

class Mappe {
    static List<String> promossi(Map<String, Integer> voti) {
        // scrivi qui
        return null;
    }
}
```

# Test
```java
eq("promossi", Mappe.promossi(Map.of("Zoe", 7, "Bob", 5, "Ada", 6, "Cid", 10)), List.of("Ada", "Cid", "Zoe"));
```

# Suggerimenti
1. `new TreeMap<>(voti)` ordina le chiavi.
2. `e.getKey()` e `e.getValue()`.

# Soluzione
```java
import java.util.*;

class Mappe {
    static List<String> promossi(Map<String, Integer> voti) {
        List<String> r = new ArrayList<>();
        for (Map.Entry<String, Integer> e : new TreeMap<>(voti).entrySet()) {
            if (e.getValue() >= 6) r.add(e.getKey());
        }
        return r;
    }
}
```
