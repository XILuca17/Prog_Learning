---
title: "Boss: il registro della scuola di magia"
type: boss
xp: 140
---

# Spiegazione
Il Fantasma del Null ha confuso il registro dei voti della scuola di magia. Rimettilo in ordine con **List, Map, Set, StringBuilder** e un po' di attenzione ai `null`.

# Esempio
```java
Map<String, List<Integer>> voti = new TreeMap<>();
```

# Esercizio
Implementa la classe `Registro`.

# Codice
```java
import java.util.*;

class Registro {
    void voto(String studente, String materia, int v) {}
    double media(String studente) { return -1; }
    List<String> materie(String studente) { return null; }
    String migliore() { return ""; }
    String pagella(String studente) { return ""; }
}
```

# Fase 1
`voto` registra un voto (da 1 a 10; i voti fuori intervallo vengono ignorati). `media` restituisce la media dei voti dello studente (0 se non ne ha). `materie` restituisce le materie in cui lo studente ha almeno un voto, in ordine alfabetico e senza doppioni.

# Test 1
```java
Registro r = new Registro();
r.voto("Ada", "pozioni", 8);
r.voto("Ada", "incantesimi", 6);
r.voto("Ada", "pozioni", 10);
r.voto("Ada", "volo", 11);
eq("media", r.media("Ada"), 8.0);
eq("materie", r.materie("Ada"), List.of("incantesimi", "pozioni"));
eq("nessun voto", r.media("Bob"), 0.0);
eq("nessuna materia", r.materie("Bob"), List.of());
```

# Fase 2
`migliore` restituisce lo studente con la media più alta (a parità quello che viene prima in ordine alfabetico), o `null` se il registro è vuoto.

# Test 2
```java
Registro r2 = new Registro();
eq("vuoto", r2.migliore(), null);
r2.voto("Zoe", "volo", 9);
r2.voto("Bob", "volo", 7);
r2.voto("Bob", "pozioni", 10);
r2.voto("Cid", "rune", 6);
r2.voto("Ann", "rune", 9);
eq("migliore", r2.migliore(), "Ann");
```

# Fase 3
`pagella` costruisce (con uno `StringBuilder`) una riga per ogni materia in ordine alfabetico nel formato `materia: media` con la media a una cifra decimale, separate da `\n`; se lo studente non ha voti restituisce `"nessun voto"`.

# Test 3
```java
Registro r3 = new Registro();
r3.voto("Ada", "rune", 7);
r3.voto("Ada", "pozioni", 8);
r3.voto("Ada", "rune", 8);
eq("pagella", r3.pagella("Ada"), "pozioni: 8.0\nrune: 7.5");
eq("pagella vuota", r3.pagella("Bob"), "nessun voto");
```

# Suggerimenti
1. Una buona struttura è `Map<String, Map<String, List<Integer>>>`: studente → (materia → voti), usando `TreeMap` così le chiavi sono già in ordine. Usa `computeIfAbsent` per creare le parti mancanti.
2. Per `migliore` scorri gli studenti della `TreeMap` (già in ordine alfabetico) e tieni quello con media strettamente maggiore.
3. `String.format(Locale.ROOT, "%.1f", media)` formatta con il punto decimale. Unisci le righe con `"\n"` solo tra una riga e l'altra.

# Soluzione
```java
import java.util.*;

class Registro {
    private final Map<String, Map<String, List<Integer>>> dati = new TreeMap<>();

    void voto(String studente, String materia, int v) {
        if (v < 1 || v > 10) return;
        dati.computeIfAbsent(studente, k -> new TreeMap<>())
            .computeIfAbsent(materia, k -> new ArrayList<>())
            .add(v);
    }

    private static double mediaDi(Collection<Integer> voti) {
        if (voti.isEmpty()) return 0;
        int s = 0;
        for (int v : voti) s += v;
        return (double) s / voti.size();
    }

    double media(String studente) {
        List<Integer> tutti = new ArrayList<>();
        for (List<Integer> l : dati.getOrDefault(studente, Map.of()).values()) tutti.addAll(l);
        return mediaDi(tutti);
    }

    List<String> materie(String studente) {
        return new ArrayList<>(dati.getOrDefault(studente, Map.of()).keySet());
    }

    String migliore() {
        String best = null;
        double max = -1;
        for (String s : dati.keySet()) {
            double m = media(s);
            if (m > max) {
                max = m;
                best = s;
            }
        }
        return best;
    }

    String pagella(String studente) {
        Map<String, List<Integer>> m = dati.get(studente);
        if (m == null || m.isEmpty()) return "nessun voto";
        StringBuilder sb = new StringBuilder();
        for (Map.Entry<String, List<Integer>> e : m.entrySet()) {
            if (sb.length() > 0) sb.append("\n");
            sb.append(e.getKey()).append(": ").append(String.format(Locale.ROOT, "%.1f", mediaDi(e.getValue())));
        }
        return sb.toString();
    }
}
```
