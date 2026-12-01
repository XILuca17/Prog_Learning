---
title: Scorrere e modificare le collezioni
type: bug
xp: 35
---

# Spiegazione
Ci sono più modi di scorrere una collezione:

```java
for (String s : lista) { ... }                // for-each: il più comodo
for (int i = 0; i < lista.size(); i++) { ... }
Iterator<String> it = lista.iterator();
while (it.hasNext()) {
    String s = it.next();
    if (s.isEmpty()) it.remove();             // rimozione sicura
}
lista.removeIf(s -> s.isEmpty());             // ancora più semplice
```

Trappola classica: **modificare** una lista (aggiungere o togliere) mentre la si scorre con un for-each lancia `ConcurrentModificationException`. Usa `it.remove()`, `removeIf`, oppure costruisci una nuova lista.

Altra trappola: `Integer` è un oggetto, quindi `==` tra due `Integer` grandi può dare `false`. Usa `equals` (o converti a `int`).

# Esempio
```java
List<Integer> v = new ArrayList<>(List.of(1, 2, 3, 4));
v.removeIf(x -> x % 2 == 0);   // [1, 3]
```

# Esercizio
`togliCorti` deve eliminare dalla lista le parole con meno di `min` lettere; `contaUguali` deve contare le posizioni in cui due liste di `Integer` hanno lo stesso valore. Correggi i bug.

# Codice
```java
import java.util.*;

class Pulizia {
    static void togliCorti(List<String> parole, int min) {
        for (String p : parole) {
            if (p.length() < min) parole.remove(p);
        }
    }

    static int contaUguali(List<Integer> a, List<Integer> b) {
        int n = 0;
        for (int i = 0; i < a.size(); i++) {
            if (a.get(i) == b.get(i)) n++;
        }
        return n;
    }
}
```

# Test
```java
List<String> l = new ArrayList<>(List.of("re", "drago", "a", "orco", "io", "elfo"));
Pulizia.togliCorti(l, 3);
eq("puliti", l, List.of("drago", "orco", "elfo"));
List<Integer> x = List.of(1, 500, 1000, 7);
List<Integer> y = new ArrayList<>();
for (int v : new int[]{1, 500, 999, 7}) y.add(Integer.valueOf(new String("" + v)));
eq("uguali", Pulizia.contaUguali(x, y), 3);
```

# Suggerimenti
1. Non rimuovere dentro un for-each: usa `parole.removeIf(p -> p.length() < min);`
2. `==` tra due `Integer` confronta gli oggetti, non i numeri: usa `a.get(i).equals(b.get(i))`.

# Soluzione
```java
import java.util.*;

class Pulizia {
    static void togliCorti(List<String> parole, int min) {
        parole.removeIf(p -> p.length() < min);
    }

    static int contaUguali(List<Integer> a, List<Integer> b) {
        int n = 0;
        for (int i = 0; i < a.size(); i++) {
            if (a.get(i).equals(b.get(i))) n++;
        }
        return n;
    }
}
```
