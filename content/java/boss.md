---
title: "Boss: la biblioteca della gilda"
type: boss
xp: 100
---

# Spiegazione
Ultima prova del mondo Java: un sistema di **prestiti** per la biblioteca della gilda. Userai classi, `ArrayList`, `HashMap` e i cicli.

```java
import java.util.*;

List<String> nomi = new ArrayList<>();
nomi.add("Ada");
Map<String, Integer> eta = new HashMap<>();
eta.put("Ada", 36);
eta.getOrDefault("Bob", 0);   // 0 se la chiave non c'è
```

# Esempio
```java
for (Map.Entry<String, Integer> e : eta.entrySet()) {
    System.out.println(e.getKey() + " " + e.getValue());
}
```

# Esercizio
Crea la classe `Biblioteca` con:

1. `void aggiungi(String titolo)` → aggiunge un libro disponibile
2. `boolean presta(String titolo, String socio)` → se il libro esiste ed è libero, lo assegna al socio e restituisce `true`; altrimenti `false`
3. `boolean restituisci(String titolo)` → libera il libro; `false` se non era in prestito
4. `List<String> disponibili()` → i titoli liberi, **in ordine alfabetico**
5. `int prestitiDi(String socio)` → quanti libri ha in prestito quel socio

# Codice
```java
import java.util.*;

public class Biblioteca {
}
```

# Test
```java
Biblioteca b = new Biblioteca();
b.aggiungi("Zanne di bit");
b.aggiungi("Algoritmi incantati");
b.aggiungi("Il drago Java");
eq("tutti disponibili", b.disponibili(), List.of("Algoritmi incantati", "Il drago Java", "Zanne di bit"));
eq("prestito ok", b.presta("Il drago Java", "Ada"), true);
eq("già prestato", b.presta("Il drago Java", "Bob"), false);
eq("libro inesistente", b.presta("Boh", "Ada"), false);
b.presta("Zanne di bit", "Ada");
eq("prestiti di Ada", b.prestitiDi("Ada"), 2);
eq("prestiti di Bob", b.prestitiDi("Bob"), 0);
eq("disponibili dopo", b.disponibili(), List.of("Algoritmi incantati"));
eq("restituzione", b.restituisci("Zanne di bit"), true);
eq("restituzione doppia", b.restituisci("Zanne di bit"), false);
eq("prestiti di Ada dopo", b.prestitiDi("Ada"), 1);
```

# Suggerimenti
1. Usa una `Map<String, String>` da titolo a socio, dove `null` significa "libero".
2. In `presta` controlla `containsKey(titolo)` e che il valore sia `null`; in `restituisci` controlla che **non** sia `null`.
3. Per `disponibili` raccogli i titoli con valore `null` in una lista e chiama `Collections.sort(lista)`.

# Soluzione
```java
import java.util.*;

public class Biblioteca {
    private final Map<String, String> prestiti = new HashMap<>();

    void aggiungi(String titolo) {
        prestiti.put(titolo, null);
    }

    boolean presta(String titolo, String socio) {
        if (!prestiti.containsKey(titolo) || prestiti.get(titolo) != null) return false;
        prestiti.put(titolo, socio);
        return true;
    }

    boolean restituisci(String titolo) {
        if (prestiti.get(titolo) == null) return false;
        prestiti.put(titolo, null);
        return true;
    }

    List<String> disponibili() {
        List<String> liberi = new ArrayList<>();
        for (Map.Entry<String, String> e : prestiti.entrySet()) {
            if (e.getValue() == null) liberi.add(e.getKey());
        }
        Collections.sort(liberi);
        return liberi;
    }

    int prestitiDi(String socio) {
        int n = 0;
        for (String s : prestiti.values()) {
            if (socio.equals(s)) n++;
        }
        return n;
    }
}
```
