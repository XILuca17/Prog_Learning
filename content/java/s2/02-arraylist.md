---
title: ArrayList e List
type: fill
xp: 30
---

# Spiegazione
Gli array hanno dimensione fissa. Una `ArrayList` invece cresce e si restringe da sola:

```java
import java.util.*;

List<String> nomi = new ArrayList<>();   // si dichiara con l'interfaccia List
nomi.add("Ada");
nomi.add(0, "Bob");          // inserisce in posizione 0
nomi.get(1);                 // "Ada"
nomi.set(1, "Cid");
nomi.remove("Bob");          // per valore
nomi.size();
nomi.contains("Cid");
Collections.sort(nomi);      // oppure nomi.sort(null)
List<Integer> fissa = List.of(1, 2, 3);   // lista immutabile
```

Le collezioni contengono solo **oggetti**: per i numeri si usano le classi "involucro" `Integer`, `Double`, `Boolean`... Java converte automaticamente (`autoboxing`). Attenzione a `remove`: su una `List<Integer>`, `remove(1)` toglie la **posizione** 1, `remove(Integer.valueOf(1))` toglie il **valore** 1.

# Esempio
```java
List<Integer> voti = new ArrayList<>(List.of(7, 5, 9));
int somma = 0;
for (int v : voti) somma += v;
```

# Esercizio
Completa la classe `Zaino`: `aggiungi` inserisce un oggetto solo se c'è posto (capacità massima) e non è già presente; `togli` lo rimuove; `ordinati` restituisce una copia ordinata alfabeticamente.

# Codice
```java
import java.util.*;

class Zaino {
    private final int capacita;
    private final List<String> oggetti = new ___<>();

    Zaino(int capacita) {
        this.capacita = capacita;
    }

    boolean aggiungi(String o) {
        if (oggetti.size() >= capacita || oggetti.___(o)) return false;
        oggetti.add(o);
        return true;
    }

    boolean togli(String o) {
        return oggetti.___(o);
    }

    int quanti() {
        return oggetti.size();
    }

    List<String> ordinati() {
        List<String> copia = new ArrayList<>(oggetti);
        Collections.___(copia);
        return copia;
    }
}
```

# Test
```java
Zaino z = new Zaino(3);
eq("aggiunge", z.aggiungi("torcia"), true);
z.aggiungi("corda");
eq("doppione", z.aggiungi("torcia"), false);
z.aggiungi("ascia");
eq("pieno", z.aggiungi("mappa"), false);
eq("quanti", z.quanti(), 3);
eq("ordinati", z.ordinati(), List.of("ascia", "corda", "torcia"));
eq("toglie", z.togli("corda"), true);
eq("toglie inesistente", z.togli("corda"), false);
eq("ora c'è posto", z.aggiungi("mappa"), true);
```

# Suggerimenti
1. L'implementazione di `List` più usata è `ArrayList`.
2. Per sapere se un elemento è presente: `contains`.
3. `remove(o)` restituisce `true` se l'ha trovato; per ordinare: `Collections.sort`.

# Soluzione
```java
import java.util.*;

class Zaino {
    private final int capacita;
    private final List<String> oggetti = new ArrayList<>();

    Zaino(int capacita) {
        this.capacita = capacita;
    }

    boolean aggiungi(String o) {
        if (oggetti.size() >= capacita || oggetti.contains(o)) return false;
        oggetti.add(o);
        return true;
    }

    boolean togli(String o) {
        return oggetti.remove(o);
    }

    int quanti() {
        return oggetti.size();
    }

    List<String> ordinati() {
        List<String> copia = new ArrayList<>(oggetti);
        Collections.sort(copia);
        return copia;
    }
}
```
