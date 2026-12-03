---
title: "Contare con merge"
type: code
xp: 25
---

# Spiegazione
Per contare, `merge(chiave, 1, Integer::sum)` aggiunge 1 al valore (o lo crea a 1 se manca):

```java
Map<String, Integer> c = new HashMap<>();
for (String p : parole) c.merge(p, 1, Integer::sum);
```

# Esempio
```java
Map<Character, Integer> c = new HashMap<>();
for (char l : "mamma".toCharArray()) c.merge(l, 1, Integer::sum);
System.out.println(c.get('m'));
```

# Esercizio
Nella classe `Mappe` completa `contaParole(String frase)`: parola (minuscola) → quante volte compare.

# Codice
```java
import java.util.*;

class Mappe {
    static Map<String, Integer> contaParole(String frase) {
        // scrivi qui
        return null;
    }
}
```

# Test
```java
eq("conteggi", Mappe.contaParole("Il gatto e il topo"), Map.of("il", 2, "gatto", 1, "e", 1, "topo", 1));
```

# Suggerimenti
1. Spezza con `split("\\s+")`.
2. `c.merge(p, 1, Integer::sum);`

# Soluzione
```java
import java.util.*;

class Mappe {
    static Map<String, Integer> contaParole(String frase) {
        Map<String, Integer> c = new HashMap<>();
        for (String p : frase.toLowerCase().strip().split("\\s+")) {
            c.merge(p, 1, Integer::sum);
        }
        return c;
    }
}
```
