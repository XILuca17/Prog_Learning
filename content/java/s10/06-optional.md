---
title: "Forse un valore: Optional"
type: code
xp: 25
---

# Spiegazione
`Optional<T>` contiene un valore **oppure niente**: è il modo moderno di evitare `null`. Molti stream lo restituiscono (`findFirst`, `max`…).

```java
Optional<String> o = parole.stream().filter(p -> p.startsWith("z")).findFirst();
o.isPresent()          // c'è?
o.orElse("nessuna")    // il valore o una riserva
Optional.empty()       // vuoto
Optional.of(x)         // pieno
```

# Esempio
```java
Optional<Integer> o = List.of(3, 9, 2).stream().max(Integer::compare);
System.out.println(o.orElse(-1));
```

# Esercizio
Nella classe `Ricerca` completa `primoNegativo(List<Integer> v)` → `Optional<Integer>` e `nomePiuLungo(List<String> v)` → `Optional<String>` (con `max` e `Comparator.comparing(String::length)`).

# Codice
```java
import java.util.*;

class Ricerca {
    static Optional<Integer> primoNegativo(List<Integer> v) {
        // scrivi qui
        return null;
    }

    static Optional<String> nomePiuLungo(List<String> v) {
        // scrivi qui
        return null;
    }
}
```

# Test
```java
eq("trovato", Ricerca.primoNegativo(List.of(3, -2, 5, -7)), Optional.of(-2));
eq("vuoto", Ricerca.primoNegativo(List.of(1, 2)), Optional.empty());
eq("più lungo", Ricerca.nomePiuLungo(List.of("re", "drago", "elfo")).orElse(""), "drago");
check("lista vuota", Ricerca.nomePiuLungo(List.of()).isEmpty(), "con la lista vuota serve Optional.empty()");
```

# Suggerimenti
1. `.filter(x -> x < 0).findFirst()`
2. `.max(Comparator.comparing(String::length))`

# Soluzione
```java
import java.util.*;

class Ricerca {
    static Optional<Integer> primoNegativo(List<Integer> v) {
        return v.stream().filter(x -> x < 0).findFirst();
    }

    static Optional<String> nomePiuLungo(List<String> v) {
        return v.stream().max(Comparator.comparing(String::length));
    }
}
```
