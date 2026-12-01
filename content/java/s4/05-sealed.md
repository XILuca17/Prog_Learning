---
title: sealed, record e pattern
type: predict
xp: 40
---

# Spiegazione
Il Java moderno (17+) permette di modellare i dati in modo molto preciso:

- **`sealed interface`** con `permits` → elenca **tutte** le classi che la possono implementare: nessun altro può aggiungerne
- **record** → classi di dati immutabili
- **pattern matching** con `instanceof` → controlla il tipo e crea la variabile in un colpo solo
- **switch expression** con `->` e `yield`
- **text block** `"""` per stringhe su più righe

```java
sealed interface Forma permits Cerchio, Quadrato {}
record Cerchio(double r) implements Forma {}
record Quadrato(double lato) implements Forma {}

static double area(Forma f) {
    if (f instanceof Cerchio c) return Math.PI * c.r() * c.r();
    if (f instanceof Quadrato q) return q.lato() * q.lato();
    throw new IllegalStateException();
}
```

`var` lascia dedurre il tipo delle variabili locali: `var lista = new ArrayList<String>();`.

# Esempio
```java
String json = """
    {"nome": "Ada"}
    """;
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```java
import java.util.*;

public class Main {
    sealed interface Azione permits Muovi, Attacca, Aspetta {}
    record Muovi(int dx, int dy) implements Azione {}
    record Attacca(String bersaglio, int danno) implements Azione {}
    record Aspetta() implements Azione {}

    static String descrivi(Azione a) {
        if (a instanceof Muovi m && m.dx() == 0 && m.dy() == 0) return "fermo";
        if (a instanceof Muovi m) return "muovo di " + (Math.abs(m.dx()) + Math.abs(m.dy()));
        if (a instanceof Attacca at) return "colpisco " + at.bersaglio() + " (" + at.danno() + ")";
        return "aspetto";
    }

    public static void main(String[] args) {
        var azioni = List.of(new Muovi(2, -3), new Attacca("orco", 7), new Muovi(0, 0), new Aspetta());
        for (var a : azioni) System.out.println(descrivi(a));
        System.out.println(new Attacca("slime", 1));
        System.out.println(new Muovi(1, 1).equals(new Muovi(1, 1)));
        int punti = 0;
        for (var a : azioni) {
            punti += switch (a.getClass().getSimpleName()) {
                case "Muovi" -> 1;
                case "Attacca" -> {
                    int bonus = ((Attacca) a).danno() > 5 ? 10 : 2;
                    yield bonus;
                }
                default -> 0;
            };
        }
        System.out.println(punti);
        String testo = """
            fine
            partita""";
        System.out.println(testo.lines().count() + " " + testo.length());
    }
}
```

# Suggerimenti
1. La distanza di `Muovi(2, -3)` è 2 + 3.
2. Un record si stampa come `Nome[campo=valore, ...]` e due record con gli stessi campi sono uguali.
3. Punti: due `Muovi` (1 ciascuno), un attacco forte (10), aspetta (0). Il text block contiene `fine`, un a capo e `partita`.

# Soluzione
```
muovo di 5
colpisco orco (7)
fermo
aspetto
Attacca[bersaglio=slime, danno=1]
true
12
2 12
```
