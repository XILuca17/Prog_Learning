---
title: Stream API
type: code
xp: 40
---

# Spiegazione
Gli **stream** elaborano collezioni in stile dichiarativo, concatenando operazioni:

```java
import java.util.stream.*;

List<String> risultato = nomi.stream()
    .filter(n -> n.length() > 3)        // tiene solo alcuni elementi
    .map(String::toUpperCase)           // trasforma
    .sorted()                           // ordina
    .limit(5)                           // al massimo 5
    .collect(Collectors.toList());      // raccoglie (oppure .toList() da Java 16)
```

Operazioni finali utili: `count()`, `anyMatch`, `allMatch`, `findFirst()` (restituisce un `Optional`), `reduce`, e per i numeri `mapToInt(...).sum()`, `.average()`, `.max()`.

I **Collectors** costruiscono risultati complessi:

```java
Collectors.joining(", ")                         // unisce stringhe
Collectors.groupingBy(Eroe::classe)              // Map<classe, List<Eroe>>
Collectors.groupingBy(Eroe::classe, Collectors.counting())
Collectors.toMap(Eroe::nome, Eroe::livello)
```

`IntStream.rangeClosed(1, 5)` genera i numeri da 1 a 5.

# Esempio
```java
int sommaQuadratiPari = IntStream.rangeClosed(1, 10)
    .filter(x -> x % 2 == 0)
    .map(x -> x * x)
    .sum();   // 220
```

# Esercizio
Con il record `Prodotto(String nome, String categoria, double prezzo)` scrivi i metodi statici di `Negozio`, **usando gli stream**:

1. `List<String> economici(List<Prodotto> p, double max)` → i nomi dei prodotti con prezzo ≤ max, in ordine alfabetico
2. `double totale(List<Prodotto> p)`
3. `Map<String, Long> perCategoria(List<Prodotto> p)` → quanti prodotti per categoria
4. `String elenco(List<Prodotto> p)` → i nomi separati da `" | "` nell'ordine originale

# Codice
```java
import java.util.*;
import java.util.stream.*;

record Prodotto(String nome, String categoria, double prezzo) {}

class Negozio {
    // scrivi qui
}
```

# Test
```java
List<Prodotto> p = List.of(
    new Prodotto("spada", "armi", 50),
    new Prodotto("arco", "armi", 35),
    new Prodotto("elmo", "armature", 20),
    new Prodotto("pozione", "consumabili", 5.5));
eq("economici", Negozio.economici(p, 35), List.of("arco", "elmo", "pozione"));
eq("totale", Negozio.totale(p), 110.5);
eq("armi", Negozio.perCategoria(p).get("armi"), 2L);
eq("categorie", Negozio.perCategoria(p).size(), 3);
eq("elenco", Negozio.elenco(p), "spada | arco | elmo | pozione");
```

# Suggerimenti
1. `p.stream().filter(x -> x.prezzo() <= max).map(Prodotto::nome).sorted().toList()`
2. `p.stream().mapToDouble(Prodotto::prezzo).sum()`
3. `Collectors.groupingBy(Prodotto::categoria, Collectors.counting())` e `Collectors.joining(" | ")`.

# Soluzione
```java
import java.util.*;
import java.util.stream.*;

record Prodotto(String nome, String categoria, double prezzo) {}

class Negozio {
    static List<String> economici(List<Prodotto> p, double max) {
        return p.stream().filter(x -> x.prezzo() <= max).map(Prodotto::nome).sorted().toList();
    }

    static double totale(List<Prodotto> p) {
        return p.stream().mapToDouble(Prodotto::prezzo).sum();
    }

    static Map<String, Long> perCategoria(List<Prodotto> p) {
        return p.stream().collect(Collectors.groupingBy(Prodotto::categoria, Collectors.counting()));
    }

    static String elenco(List<Prodotto> p) {
        return p.stream().map(Prodotto::nome).collect(Collectors.joining(" | "));
    }
}
```
