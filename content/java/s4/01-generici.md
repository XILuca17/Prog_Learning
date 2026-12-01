---
title: Generics
type: code
xp: 35
---

# Spiegazione
I **generics** permettono di scrivere classi e metodi che funzionano con qualsiasi tipo, mantenendo i controlli del compilatore. È così che sono fatte `List<T>` e `Map<K, V>`.

```java
class Scatola<T> {
    private T contenuto;
    void metti(T x) { contenuto = x; }
    T prendi() { return contenuto; }
}

Scatola<String> s = new Scatola<>();   // <> = il compilatore deduce il tipo
s.metti("gemma");
String g = s.prendi();                 // nessun cast necessario
```

Metodi generici e **limiti** (bound):

```java
static <T> T primo(List<T> lista) { return lista.get(0); }

static <T extends Comparable<T>> T massimo(List<T> lista) { ... }   // T deve essere confrontabile

static double somma(List<? extends Number> numeri) { ... }   // wildcard: lista di qualunque sottotipo di Number
```

I generics funzionano solo con **oggetti**: `List<int>` non esiste, si usa `List<Integer>`.

# Esempio
```java
record Coppia<A, B>(A primo, B secondo) {}
Coppia<String, Integer> c = new Coppia<>("Ada", 36);
```

# Esercizio
Scrivi:

1. la classe generica `Cassaforte<T>` con `void deposita(T x)`, `T ultimo()` (l'ultimo depositato, o `null`) e `int quanti()`
2. il metodo statico generico `Utili.massimo(List<T> lista)` per `T extends Comparable<T>` (restituisce `null` se la lista è vuota)
3. `Utili.somma(List<? extends Number> numeri)` → la somma come `double`

# Codice
```java
import java.util.*;

// scrivi qui
```

# Test
```java
Cassaforte<String> c = new Cassaforte<>();
eq("vuota", c.ultimo(), null);
c.deposita("rubino");
c.deposita("zaffiro");
eq("ultimo", c.ultimo(), "zaffiro");
eq("quanti", c.quanti(), 2);
eq("massimo int", Utili.massimo(List.of(3, 9, 4)), 9);
eq("massimo stringhe", Utili.massimo(List.of("orco", "drago", "troll")), "troll");
eq("massimo vuoto", Utili.<Integer>massimo(List.of()), null);
eq("somma mista", Utili.somma(List.of(1, 2.5, 3L)), 6.5);
```

# Suggerimenti
1. `class Cassaforte<T> { private final List<T> dati = new ArrayList<>(); ... }`
2. `static <T extends Comparable<T>> T massimo(List<T> lista)` e confronta con `x.compareTo(max) > 0`.
3. Per sommare: `for (Number n : numeri) s += n.doubleValue();`

# Soluzione
```java
import java.util.*;

class Cassaforte<T> {
    private final List<T> dati = new ArrayList<>();

    void deposita(T x) { dati.add(x); }

    T ultimo() { return dati.isEmpty() ? null : dati.get(dati.size() - 1); }

    int quanti() { return dati.size(); }
}

class Utili {
    static <T extends Comparable<T>> T massimo(List<T> lista) {
        T max = null;
        for (T x : lista) {
            if (max == null || x.compareTo(max) > 0) max = x;
        }
        return max;
    }

    static double somma(List<? extends Number> numeri) {
        double s = 0;
        for (Number n : numeri) s += n.doubleValue();
        return s;
    }
}
```
