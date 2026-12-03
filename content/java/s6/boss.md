---
title: "Boss: il quartiermastro"
type: boss
xp: 120
---

# Spiegazione
Il quartiermastro gestisce l'inventario della nave.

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

class Stiva {
    // scrivi qui i metodi static
}
```

# Fase 1
Nella classe `Stiva` scrivi `static int conta(int[] v, int x)`.

# Test 1
```java
eq("tre 1", Stiva.conta(new int[]{1, 3, 1, 1}, 1), 3);
eq("nessuno", Stiva.conta(new int[]{2}, 9), 0);
```

# Suggerimenti 1
1. Un for-each e un contatore.
2. Confronta `n == x`.

# Fase 2
Aggiungi `static List<String> aggiungiUnico(List<String> lista, String oggetto)`: aggiunge solo se manca e restituisce la lista.

# Test 2
```java
eq("aggiunto", Stiva.aggiungiUnico(new ArrayList<>(List.of("a")), "b"), List.of("a", "b"));
eq("doppione", Stiva.aggiungiUnico(new ArrayList<>(List.of("a")), "a"), List.of("a"));
```

# Suggerimenti 2
1. `if (!lista.contains(oggetto))`
2. Poi `return lista;`

# Fase 3
Aggiungi `static List<Integer> unisciOrdinate(List<Integer> a, List<Integer> b)`: una nuova lista con tutti gli elementi, ordinata.

# Test 3
```java
eq("unite", Stiva.unisciOrdinate(List.of(5, 1), List.of(3, 9)), List.of(1, 3, 5, 9));
```

# Suggerimenti 3
1. `new ArrayList<>(a)` copia a.
2. `addAll(b)` e poi `Collections.sort`.

# Suggerimenti
1. Un for-each e un contatore.
2. Confronta `n == x`.

# Soluzione
```java
import java.util.*;

class Stiva {
    static int conta(int[] v, int x) {
        int c = 0;
        for (int n : v) if (n == x) c++;
        return c;
    }

    static List<String> aggiungiUnico(List<String> lista, String oggetto) {
        if (!lista.contains(oggetto)) lista.add(oggetto);
        return lista;
    }

    static List<Integer> unisciOrdinate(List<Integer> a, List<Integer> b) {
        List<Integer> r = new ArrayList<>(a);
        r.addAll(b);
        Collections.sort(r);
        return r;
    }
}
```
