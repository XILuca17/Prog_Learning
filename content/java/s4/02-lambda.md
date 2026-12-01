---
title: Lambda e interfacce funzionali
type: fill
xp: 35
---

# Spiegazione
Una **lambda** è una funzione scritta al volo. In Java è l'implementazione di una **interfaccia funzionale**: un'interfaccia con un solo metodo astratto.

```java
import java.util.function.*;

Function<Integer, Integer> doppio = x -> x * 2;       // T -> R      .apply(x)
Predicate<String> lunga = s -> s.length() > 5;        // T -> boolean .test(x)
Consumer<String> stampa = s -> System.out.println(s); // T -> niente  .accept(x)
Supplier<Double> caso = () -> Math.random();          // () -> T     .get()
BiFunction<Integer, Integer, Integer> somma = (a, b) -> a + b;
UnaryOperator<String> urla = String::toUpperCase;     // riferimento a metodo
```

Le funzioni si possono combinare: `f.andThen(g)`, `p.negate()`, `p.and(q)`. E i `Comparator` si costruiscono in modo dichiarativo:

```java
lista.sort(Comparator.comparing(Eroe::livello).reversed().thenComparing(Eroe::nome));
```

# Esempio
```java
List<String> nomi = new ArrayList<>(List.of("Bob", "ada", "Cid"));
nomi.sort(String::compareToIgnoreCase);
nomi.forEach(System.out::println);
```

# Esercizio
Completa la classe `Funzioni`.

# Codice
```java
import java.util.*;
import java.util.function.*;

record Eroe(String nome, int livello) {}

class Funzioni {
    static List<Integer> trasforma(List<Integer> v, Function<Integer, Integer> f) {
        List<Integer> r = new ArrayList<>();
        for (int x : v) r.add(f.___(x));
        return r;
    }

    static List<String> filtra(List<String> v, ___<String> p) {
        List<String> r = new ArrayList<>();
        for (String s : v) if (p.test(s)) r.add(s);
        return r;
    }

    static Function<Integer, Integer> componi(Function<Integer, Integer> f, Function<Integer, Integer> g) {
        return f.___(g);
    }

    static void ordina(List<Eroe> eroi) {
        eroi.sort(Comparator.comparing(Eroe::livello).___().thenComparing(Eroe::nome));
    }
}
```

# Test
```java
eq("trasforma", Funzioni.trasforma(List.of(1, 2, 3), x -> x * x), List.of(1, 4, 9));
eq("filtra", Funzioni.filtra(List.of("re", "drago", "mago"), s -> s.length() > 2), List.of("drago", "mago"));
Function<Integer, Integer> f = Funzioni.componi(x -> x + 1, x -> x * 10);
eq("prima f poi g", f.apply(2), 30);
List<Eroe> e = new ArrayList<>(List.of(new Eroe("Bob", 3), new Eroe("Ada", 5), new Eroe("Cid", 5)));
Funzioni.ordina(e);
eq("primo", e.get(0).nome(), "Ada");
eq("secondo", e.get(1).nome(), "Cid");
eq("ultimo", e.get(2).nome(), "Bob");
```

# Suggerimenti
1. Il metodo di `Function` si chiama `apply`.
2. L'interfaccia funzionale che restituisce un booleano è `Predicate`.
3. "Prima f, poi g" è `f.andThen(g)`; per invertire un comparator si usa `reversed()`.

# Soluzione
```java
import java.util.*;
import java.util.function.*;

record Eroe(String nome, int livello) {}

class Funzioni {
    static List<Integer> trasforma(List<Integer> v, Function<Integer, Integer> f) {
        List<Integer> r = new ArrayList<>();
        for (int x : v) r.add(f.apply(x));
        return r;
    }

    static List<String> filtra(List<String> v, Predicate<String> p) {
        List<String> r = new ArrayList<>();
        for (String s : v) if (p.test(s)) r.add(s);
        return r;
    }

    static Function<Integer, Integer> componi(Function<Integer, Integer> f, Function<Integer, Integer> g) {
        return f.andThen(g);
    }

    static void ordina(List<Eroe> eroi) {
        eroi.sort(Comparator.comparing(Eroe::livello).reversed().thenComparing(Eroe::nome));
    }
}
```
