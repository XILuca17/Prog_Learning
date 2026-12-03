---
title: "Boss: il bibliotecario oscuro"
type: boss
xp: 120
---

# Spiegazione
Il bibliotecario archivia tutto in mappe.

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

class Biblioteca {
    // scrivi qui i metodi static
}
```

# Fase 1
Nella classe `Biblioteca` scrivi `static Map<Character, List<String>> perIniziale(List<String> nomi)` (nell'ordine originale).

# Test 1
```java
Map<Character, List<String>> g = Biblioteca.perIniziale(List.of("Ada", "Bob", "Alan"));
eq("A", g.get('A'), List.of("Ada", "Alan"));
eq("B", g.get('B'), List.of("Bob"));
```

# Suggerimenti 1
1. `g.computeIfAbsent(n.charAt(0), k -> new ArrayList<>()).add(n);`
2. Oppure controlla prima con `containsKey`.

# Fase 2
Aggiungi `static String piuFrequente(List<String> v)` (a parità, il primo in ordine alfabetico).

# Test 2
```java
eq("frequente", Biblioteca.piuFrequente(List.of("b", "a", "b", "a", "c")), "a");
```

# Suggerimenti 2
1. Conta in una `TreeMap` (già ordinata).
2. Aggiorna solo se il conteggio è strettamente maggiore.

# Fase 3
Aggiungi `static List<String> mancanti(List<String> richiesti, List<String> posseduti)`: i richiesti non posseduti, ordinati e senza doppioni.

# Test 3
```java
eq("mancanti", Biblioteca.mancanti(List.of("mappa", "corda", "torcia", "mappa"), List.of("corda")), List.of("mappa", "torcia"));
```

# Suggerimenti 3
1. Un `TreeSet` con i richiesti.
2. `removeAll(posseduti)` e poi `new ArrayList<>(set)`.

# Suggerimenti
1. `g.computeIfAbsent(n.charAt(0), k -> new ArrayList<>()).add(n);`
2. Oppure controlla prima con `containsKey`.

# Soluzione
```java
import java.util.*;

class Biblioteca {
    static Map<Character, List<String>> perIniziale(List<String> nomi) {
        Map<Character, List<String>> g = new HashMap<>();
        for (String n : nomi) g.computeIfAbsent(n.charAt(0), k -> new ArrayList<>()).add(n);
        return g;
    }

    static String piuFrequente(List<String> v) {
        Map<String, Integer> c = new TreeMap<>();
        for (String x : v) c.merge(x, 1, Integer::sum);
        String best = null;
        int n = 0;
        for (Map.Entry<String, Integer> e : c.entrySet()) {
            if (e.getValue() > n) {
                best = e.getKey();
                n = e.getValue();
            }
        }
        return best;
    }

    static List<String> mancanti(List<String> richiesti, List<String> posseduti) {
        Set<String> s = new TreeSet<>(richiesti);
        s.removeAll(posseduti);
        return new ArrayList<>(s);
    }
}
```
