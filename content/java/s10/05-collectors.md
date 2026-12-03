---
title: "Raggruppare con Collectors"
type: code
xp: 25
---

# Spiegazione
`collect` con i `Collectors` raccoglie in forme diverse:

```java
import java.util.stream.*;

Map<Integer, List<String>> perLung = parole.stream()
    .collect(Collectors.groupingBy(String::length));
Map<String, Long> conti = parole.stream()
    .collect(Collectors.groupingBy(p -> p, Collectors.counting()));
String unite = parole.stream().collect(Collectors.joining(", "));
```

# Esempio
```java
System.out.println(Stream.of("a", "b", "c").collect(Collectors.joining("-")));
```

# Esercizio
Nella classe `Flussi` completa `perIniziale(List<String> nomi)` → `Map<Character, List<String>>` con `groupingBy`, e `elenco(List<String> v)` che unisce gli elementi **ordinati** con `", "`.

# Codice
```java
import java.util.*;
import java.util.stream.*;

class Flussi {
    static Map<Character, List<String>> perIniziale(List<String> nomi) {
        // scrivi qui
        return null;
    }

    static String elenco(List<String> v) {
        // scrivi qui
        return "";
    }
}
```

# Test
```java
Map<Character, List<String>> g = Flussi.perIniziale(List.of("Ada", "Bob", "Alan"));
eq("A", g.get('A'), List.of("Ada", "Alan"));
eq("B", g.get('B'), List.of("Bob"));
eq("elenco", Flussi.elenco(List.of("mappa", "arco", "corda")), "arco, corda, mappa");
```

# Suggerimenti
1. `Collectors.groupingBy(n -> n.charAt(0))`
2. `.sorted().collect(Collectors.joining(", "))`

# Soluzione
```java
import java.util.*;
import java.util.stream.*;

class Flussi {
    static Map<Character, List<String>> perIniziale(List<String> nomi) {
        return nomi.stream().collect(Collectors.groupingBy(n -> n.charAt(0)));
    }

    static String elenco(List<String> v) {
        return v.stream().sorted().collect(Collectors.joining(", "));
    }
}
```
