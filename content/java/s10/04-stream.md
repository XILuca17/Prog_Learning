---
title: "Stream: filtrare e trasformare"
type: code
xp: 25
---

# Spiegazione
Gli **stream** elaborano una collezione come in una catena di montaggio:

```java
List<Integer> quadratiPari = numeri.stream()
    .filter(n -> n % 2 == 0)      // tiene i pari
    .map(n -> n * n)              // li trasforma
    .toList();                    // raccoglie

int somma = numeri.stream().mapToInt(n -> n).sum();
long quanti = parole.stream().filter(p -> p.length() > 3).count();
```

# Esempio
```java
List<Integer> v = List.of(1, 2, 3, 4);
System.out.println(v.stream().filter(x -> x > 2).toList());
```

# Esercizio
Nella classe `Flussi` completa `lunghezzeLunghe(List<String> parole)` (le lunghezze delle parole con più di 3 lettere) e `sommaQuadrati(List<Integer> v)`, usando gli stream.

# Codice
```java
import java.util.*;

class Flussi {
    static List<Integer> lunghezzeLunghe(List<String> parole) {
        // scrivi qui
        return null;
    }

    static int sommaQuadrati(List<Integer> v) {
        // scrivi qui
        return -1;
    }
}
```

# Test
```java
eq("lunghe", Flussi.lunghezzeLunghe(List.of("re", "drago", "elfo", "su")), List.of(5, 4));
eq("quadrati", Flussi.sommaQuadrati(List.of(1, 2, 3)), 14);
eq("vuota", Flussi.sommaQuadrati(List.of()), 0);
```

# Suggerimenti
1. `.filter(...)` poi `.map(String::length)` poi `.toList()`.
2. `mapToInt(x -> x * x).sum()`

# Soluzione
```java
import java.util.*;

class Flussi {
    static List<Integer> lunghezzeLunghe(List<String> parole) {
        return parole.stream().filter(p -> p.length() > 3).map(String::length).toList();
    }

    static int sommaQuadrati(List<Integer> v) {
        return v.stream().mapToInt(x -> x * x).sum();
    }
}
```
