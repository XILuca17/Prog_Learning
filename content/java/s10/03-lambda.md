---
title: "Lambda"
type: code
xp: 25
---

# Spiegazione
Una **lambda** è una funzione scritta al volo: `x -> x * 2`. Si usa dove serve un'**interfaccia funzionale** (con un solo metodo), come `Function`, `Predicate` o `Comparator`:

```java
Function<Integer, Integer> doppio = x -> x * 2;
doppio.apply(5);    // 10
Predicate<String> lunga = s -> s.length() > 5;
parole.sort((a, b) -> a.length() - b.length());
```

# Esempio
```java
Function<Integer, Integer> quadrato = x -> x * x;
System.out.println(quadrato.apply(9));
```

# Esercizio
Nella classe `Lambda` completa `perLunghezza(List<String> v)` (una copia ordinata per lunghezza e, a parità, alfabetica, usando `Comparator.comparing(String::length).thenComparing(...)` o una lambda) e `moltiplicatore(int k)` che restituisce una `Function<Integer, Integer>`.

# Codice
```java
import java.util.*;
import java.util.function.*;

class Lambda {
    static List<String> perLunghezza(List<String> v) {
        // scrivi qui
        return v;
    }

    static Function<Integer, Integer> moltiplicatore(int k) {
        // scrivi qui
        return null;
    }
}
```

# Test
```java
eq("ordinate", Lambda.perLunghezza(List.of("orco", "re", "elfo", "su")), List.of("re", "su", "elfo", "orco"));
eq("triplo", Lambda.moltiplicatore(3).apply(5), 15);
```

# Suggerimenti
1. Copia la lista prima di ordinarla.
2. `return x -> x * k;`

# Soluzione
```java
import java.util.*;
import java.util.function.*;

class Lambda {
    static List<String> perLunghezza(List<String> v) {
        List<String> r = new ArrayList<>(v);
        r.sort(Comparator.comparing(String::length).thenComparing(Comparator.naturalOrder()));
        return r;
    }

    static Function<Integer, Integer> moltiplicatore(int k) {
        return x -> x * k;
    }
}
```
