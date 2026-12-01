---
title: HashMap e HashSet
type: code
xp: 35
---

# Spiegazione
Una **mappa** associa chiavi a valori:

```java
Map<String, Integer> punti = new HashMap<>();
punti.put("Ada", 10);
punti.get("Ada");                       // 10
punti.get("Zoe");                       // null! (chiave assente)
punti.getOrDefault("Zoe", 0);           // 0
punti.containsKey("Ada");
punti.merge("Ada", 5, Integer::sum);    // somma 5 al valore esistente (o lo crea)
for (Map.Entry<String, Integer> e : punti.entrySet()) {
    e.getKey(); e.getValue();
}
```

- `HashMap` → nessun ordine garantito, molto veloce
- `TreeMap` → chiavi in ordine
- `LinkedHashMap` → ordine di inserimento

Un **insieme** (`Set`) contiene elementi senza doppioni: `HashSet`, `TreeSet` (ordinato), `LinkedHashSet`.

```java
Set<String> visti = new HashSet<>();
visti.add("a");    // true
visti.add("a");    // false: c'era già
```

# Esempio
```java
Map<Character, Integer> conta = new TreeMap<>();
for (char c : "banana".toCharArray()) conta.merge(c, 1, Integer::sum);
// {a=3, b=1, n=2}
```

# Esercizio
Nella classe `Statistiche` scrivi i metodi statici:

1. `Map<String, Integer> conta(List<String> parole)`
2. `Map<Integer, List<String>> perLunghezza(List<String> parole)` → raggruppa le parole per lunghezza (le chiavi in ordine crescente, le parole nell'ordine in cui compaiono)
3. `String primoRipetuto(List<String> parole)` → la prima parola che compare una seconda volta, o `null`

# Codice
```java
import java.util.*;

class Statistiche {
    // scrivi qui
}
```

# Test
```java
List<String> p = List.of("re", "orco", "elfo", "re", "nano", "elfo", "re");
Map<String, Integer> c = Statistiche.conta(p);
eq("re", c.get("re"), 3);
eq("chiavi", c.size(), 4);
Map<Integer, List<String>> g = Statistiche.perLunghezza(List.of("re", "orco", "sì", "drago"));
eq("chiavi ordinate", new ArrayList<>(g.keySet()), List.of(2, 4, 5));
eq("lunghezza 2", g.get(2), List.of("re", "sì"));
eq("primo ripetuto", Statistiche.primoRipetuto(p), "re");
eq("nessun ripetuto", Statistiche.primoRipetuto(List.of("a", "b")), null);
```

# Suggerimenti
1. `m.merge(parola, 1, Integer::sum)` conta in una riga.
2. Per raggruppare usa una `TreeMap` e `g.computeIfAbsent(len, k -> new ArrayList<>()).add(parola)`.
3. Con un `HashSet`: se `add` restituisce `false` la parola era già stata vista.

# Soluzione
```java
import java.util.*;

class Statistiche {
    static Map<String, Integer> conta(List<String> parole) {
        Map<String, Integer> m = new HashMap<>();
        for (String p : parole) m.merge(p, 1, Integer::sum);
        return m;
    }

    static Map<Integer, List<String>> perLunghezza(List<String> parole) {
        Map<Integer, List<String>> g = new TreeMap<>();
        for (String p : parole) g.computeIfAbsent(p.length(), k -> new ArrayList<>()).add(p);
        return g;
    }

    static String primoRipetuto(List<String> parole) {
        Set<String> visti = new HashSet<>();
        for (String p : parole) {
            if (!visti.add(p)) return p;
        }
        return null;
    }
}
```
