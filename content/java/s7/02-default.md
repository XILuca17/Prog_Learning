---
title: "Chiavi che mancano: getOrDefault"
type: code
xp: 25
---

# Spiegazione
`get` su una chiave che manca dà `null` (e con un `int` causerebbe un errore!). `getOrDefault` dà un valore di riserva:

```java
prezzi.getOrDefault("arco", 0)   // 0 se manca
```

# Esempio
```java
Map<String, Integer> p = Map.of("mela", 1);
System.out.println(p.getOrDefault("pera", -1));
```

# Esercizio
Nella classe `Mappe` completa `prezzo(Map<String, Integer> listino, String oggetto)`: il prezzo oppure -1.

# Codice
```java
import java.util.*;

class Mappe {
    static int prezzo(Map<String, Integer> listino, String oggetto) {
        // scrivi qui
        return 0;
    }
}
```

# Test
```java
Map<String, Integer> l = Map.of("spada", 50, "sasso", 0);
eq("presente", Mappe.prezzo(l, "spada"), 50);
eq("gratis", Mappe.prezzo(l, "sasso"), 0);
eq("assente", Mappe.prezzo(l, "arco"), -1);
```

# Suggerimenti
1. `listino.getOrDefault(oggetto, -1)`
2. Una sola riga!

# Soluzione
```java
import java.util.*;

class Mappe {
    static int prezzo(Map<String, Integer> listino, String oggetto) {
        return listino.getOrDefault(oggetto, -1);
    }
}
```
