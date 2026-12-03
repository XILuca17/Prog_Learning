---
title: "Boss: il Re della JVM"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss di Java usa tutto il linguaggio moderno.

# Esempio
```java
public class Main {
    public static void main(String[] args) {
        // scrivi qui
    }
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```java
import java.util.*;
import java.util.stream.*;

// scrivi qui il record Giocatore e la classe Torneo
```

# Fase 1
Crea il record `Giocatore(String nome, int punti)` e la classe `Torneo` con `static List<String> classifica(List<Giocatore> v)`: i nomi per punti decrescenti (a parità, alfabetico), usando uno stream.

# Test 1
```java
eq("classifica", Torneo.classifica(List.of(new Giocatore("Bob", 5), new Giocatore("Zoe", 9), new Giocatore("Ada", 9))), List.of("Ada", "Zoe", "Bob"));
```

# Suggerimenti 1
1. `.sorted(Comparator.comparing(Giocatore::punti).reversed().thenComparing(Giocatore::nome))`
2. Poi `.map(Giocatore::nome).toList()`.

# Fase 2
Aggiungi `static Optional<Giocatore> migliore(List<Giocatore> v)` e `static double media(List<Giocatore> v)` (0 se vuota).

# Test 2
```java
eq("migliore", Torneo.migliore(List.of(new Giocatore("Bob", 5), new Giocatore("Ada", 9))).map(Giocatore::nome).orElse(""), "Ada");
check("vuoto", Torneo.migliore(List.of()).isEmpty(), "con la lista vuota serve Optional.empty()");
eq("media", Torneo.media(List.of(new Giocatore("a", 4), new Giocatore("b", 6))), 5.0);
eq("media vuota", Torneo.media(List.of()), 0.0);
```

# Suggerimenti 2
1. `.max(Comparator.comparing(Giocatore::punti))`
2. `.mapToInt(Giocatore::punti).average().orElse(0)`

# Fase 3
Aggiungi `static Map<Boolean, List<String>> promossi(List<Giocatore> v, int soglia)`: con `Collectors.partitioningBy` divide i nomi in chi ha almeno la soglia (`true`) e chi no (`false`).

# Test 3
```java
Map<Boolean, List<String>> m = Torneo.promossi(List.of(new Giocatore("Ada", 9), new Giocatore("Bob", 3), new Giocatore("Cid", 6)), 6);
eq("promossi", m.get(true), List.of("Ada", "Cid"));
eq("bocciati", m.get(false), List.of("Bob"));
```

# Suggerimenti 3
1. `Collectors.partitioningBy(g -> g.punti() >= soglia, Collectors.mapping(Giocatore::nome, Collectors.toList()))`
2. L'ordine resta quello originale.

# Suggerimenti
1. `.sorted(Comparator.comparing(Giocatore::punti).reversed().thenComparing(Giocatore::nome))`
2. Poi `.map(Giocatore::nome).toList()`.

# Soluzione
```java
import java.util.*;
import java.util.stream.*;

record Giocatore(String nome, int punti) {}

class Torneo {
    static List<String> classifica(List<Giocatore> v) {
        return v.stream()
            .sorted(Comparator.comparing(Giocatore::punti).reversed().thenComparing(Giocatore::nome))
            .map(Giocatore::nome)
            .toList();
    }

    static Optional<Giocatore> migliore(List<Giocatore> v) {
        return v.stream().max(Comparator.comparing(Giocatore::punti));
    }

    static double media(List<Giocatore> v) {
        return v.stream().mapToInt(Giocatore::punti).average().orElse(0);
    }

    static Map<Boolean, List<String>> promossi(List<Giocatore> v, int soglia) {
        return v.stream().collect(Collectors.partitioningBy(g -> g.punti() >= soglia, Collectors.mapping(Giocatore::nome, Collectors.toList())));
    }
}
```
