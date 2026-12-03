---
title: "Ordinare liste: Collections"
type: code
xp: 25
---

# Spiegazione
```java
Collections.sort(lista);                       // crescente
lista.sort(Comparator.reverseOrder());         // decrescente
Collections.max(lista)
Collections.frequency(lista, x)                // quante volte
```

# Esempio
```java
List<Integer> v = new ArrayList<>(List.of(5, 20, 3));
Collections.sort(v);
System.out.println(v + " " + Collections.max(v));
```

# Esercizio
Nella classe `Liste` completa `ordinateUniche(List<String> parole)`: una nuova lista senza doppioni, in ordine alfabetico.

# Codice
```java
import java.util.*;

class Liste {
    static List<String> ordinateUniche(List<String> parole) {
        // scrivi qui
        return parole;
    }
}
```

# Test
```java
eq("uniche", Liste.ordinateUniche(List.of("mappa", "corda", "mappa", "arco")), List.of("arco", "corda", "mappa"));
```

# Suggerimenti
1. Aggiungi solo se `!r.contains(p)`.
2. Poi `Collections.sort(r)`.

# Soluzione
```java
import java.util.*;

class Liste {
    static List<String> ordinateUniche(List<String> parole) {
        List<String> r = new ArrayList<>();
        for (String p : parole) {
            if (!r.contains(p)) r.add(p);
        }
        Collections.sort(r);
        return r;
    }
}
```
