---
title: "Boss: il mercato del Robot Compilatore"
type: boss
xp: 170
---

# Spiegazione
Il boss finale di Java: il Robot Compilatore gestisce il mercato del regno e vuole un sistema di analisi degli ordini. Userai **record, generics, lambda, stream, Optional e Collectors**.

# Esempio
```java
ordini.stream().collect(Collectors.groupingBy(Ordine::cliente));
```

# Esercizio
Un `Ordine` ha un id, un cliente e una lista di `Riga` (prodotto, quantità, prezzo unitario in centesimi).

# Codice
```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;

record Riga(String prodotto, int quantita, int prezzoCent) {}
record Ordine(int id, String cliente, List<Riga> righe) {}

class Mercato {
    private final List<Ordine> ordini = new ArrayList<>();

    void registra(Ordine o) {}
    static int totale(Ordine o) { return 0; }
    int incasso() { return 0; }
    Optional<Ordine> ordinePiuRicco() { return Optional.empty(); }
    Map<String, Integer> spesaPerCliente() { return Map.of(); }
    List<String> topProdotti(int n) { return List.of(); }
    <T> List<T> estrai(Predicate<Ordine> filtro, Function<Ordine, T> f) { return List.of(); }
}
```

# Fase 1
`registra` aggiunge un ordine, ma lancia `IllegalArgumentException` se ha **zero righe** o se esiste già un ordine con lo stesso id. `totale` calcola il totale in centesimi di un ordine; `incasso` la somma di tutti gli ordini. Usa gli stream.

# Test 1
```java
Mercato m1 = new Mercato();
m1.registra(new Ordine(1, "Ada", List.of(new Riga("pane", 2, 150), new Riga("mela", 3, 40))));
m1.registra(new Ordine(2, "Bob", List.of(new Riga("spada", 1, 5000))));
eq("totale", Mercato.totale(new Ordine(9, "x", List.of(new Riga("a", 4, 25)))), 100);
eq("incasso", m1.incasso(), 5420);
boolean dup = false;
try { m1.registra(new Ordine(1, "Cid", List.of(new Riga("x", 1, 1)))); } catch (IllegalArgumentException e) { dup = true; }
eq("id duplicato", dup, true);
boolean vuoto = false;
try { m1.registra(new Ordine(3, "Cid", List.of())); } catch (IllegalArgumentException e) { vuoto = true; }
eq("ordine vuoto", vuoto, true);
eq("incasso invariato", m1.incasso(), 5420);
```

# Fase 2
`ordinePiuRicco` restituisce l'ordine con il totale più alto (vuoto se non ci sono ordini). `spesaPerCliente` restituisce una mappa **ordinata per nome** cliente → totale speso.

# Test 2
```java
Mercato m2 = new Mercato();
eq("nessun ordine", m2.ordinePiuRicco().isPresent(), false);
m2.registra(new Ordine(1, "Zoe", List.of(new Riga("arco", 1, 3000))));
m2.registra(new Ordine(2, "Ada", List.of(new Riga("elmo", 2, 1000))));
m2.registra(new Ordine(3, "Zoe", List.of(new Riga("freccia", 10, 50))));
eq("più ricco", m2.ordinePiuRicco().map(Ordine::id).orElse(-1), 1);
eq("spesa", m2.spesaPerCliente().toString(), "{Ada=2000, Zoe=3500}");
```

# Fase 3
`topProdotti(n)` restituisce i nomi degli `n` prodotti con più **pezzi venduti** in totale (a parità in ordine alfabetico). `estrai` è un metodo **generico**: restituisce, nell'ordine di registrazione, il risultato di `f` per ogni ordine che soddisfa `filtro`.

# Test 3
```java
Mercato m3 = new Mercato();
m3.registra(new Ordine(1, "Ada", List.of(new Riga("mela", 5, 10), new Riga("pera", 2, 10))));
m3.registra(new Ordine(2, "Bob", List.of(new Riga("pera", 3, 10), new Riga("uva", 1, 10))));
m3.registra(new Ordine(3, "Cid", List.of(new Riga("uva", 9, 10))));
eq("top 2", m3.topProdotti(2), List.of("uva", "mela"));
eq("top 3", m3.topProdotti(3), List.of("uva", "mela", "pera"));
List<String> clienti = m3.estrai(o -> Mercato.totale(o) >= 50, Ordine::cliente);
eq("estrai clienti", clienti, List.of("Ada", "Cid"));
List<Integer> righe = m3.estrai(o -> true, o -> o.righe().size());
eq("estrai numeri", righe, List.of(2, 2, 1));
```

# Suggerimenti
1. `o.righe().stream().mapToInt(r -> r.quantita() * r.prezzoCent()).sum()`; per il duplicato `ordini.stream().anyMatch(x -> x.id() == o.id())`.
2. `ordini.stream().max(Comparator.comparingInt(Mercato::totale))` restituisce già un Optional. Per la mappa ordinata: `Collectors.groupingBy(Ordine::cliente, TreeMap::new, Collectors.summingInt(Mercato::totale))`.
3. Usa `flatMap(o -> o.righe().stream())` e raggruppa per prodotto sommando le quantità; poi ordina le voci con un comparator su valore decrescente e chiave crescente, e `limit(n)`.

# Soluzione
```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;

record Riga(String prodotto, int quantita, int prezzoCent) {}
record Ordine(int id, String cliente, List<Riga> righe) {}

class Mercato {
    private final List<Ordine> ordini = new ArrayList<>();

    void registra(Ordine o) {
        if (o.righe().isEmpty()) throw new IllegalArgumentException("ordine vuoto");
        if (ordini.stream().anyMatch(x -> x.id() == o.id())) throw new IllegalArgumentException("id duplicato");
        ordini.add(o);
    }

    static int totale(Ordine o) {
        return o.righe().stream().mapToInt(r -> r.quantita() * r.prezzoCent()).sum();
    }

    int incasso() {
        return ordini.stream().mapToInt(Mercato::totale).sum();
    }

    Optional<Ordine> ordinePiuRicco() {
        return ordini.stream().max(Comparator.comparingInt(Mercato::totale));
    }

    Map<String, Integer> spesaPerCliente() {
        return ordini.stream().collect(Collectors.groupingBy(Ordine::cliente, TreeMap::new, Collectors.summingInt(Mercato::totale)));
    }

    List<String> topProdotti(int n) {
        Map<String, Integer> pezzi = ordini.stream()
            .flatMap(o -> o.righe().stream())
            .collect(Collectors.groupingBy(Riga::prodotto, Collectors.summingInt(Riga::quantita)));
        return pezzi.entrySet().stream()
            .sorted(Map.Entry.<String, Integer>comparingByValue().reversed().thenComparing(Map.Entry.comparingByKey()))
            .limit(n)
            .map(Map.Entry::getKey)
            .toList();
    }

    <T> List<T> estrai(Predicate<Ordine> filtro, Function<Ordine, T> f) {
        return ordini.stream().filter(filtro).map(f).toList();
    }
}
```
