---
title: "Boss: lo zoo polimorfico"
type: boss
xp: 120
---

# Spiegazione
Nello zoo ogni animale fa a modo suo.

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

// scrivi qui le classi
```

# Fase 1
Crea la classe astratta `Animale` (campo `nome`, costruttore, `abstract String verso()`, `String presentati()` → `"NOME fa VERSO"`) e le figlie `Gatto` (`"miao"`) e `Cane` (`"bau"`).

# Test 1
```java
eq("gatto", new Gatto("Micio").presentati(), "Micio fa miao");
Animale a = new Cane("Fido");
eq("cane", a.verso(), "bau");
```

# Suggerimenti 1
1. Le figlie chiamano `super(nome)`.
2. `presentati` usa `verso()`.

# Fase 2
Crea l'eccezione `AnimaleSconosciuto` (estende `RuntimeException`) e la classe `Zoo` con `static Animale crea(String tipo, String nome)`: `"gatto"` o `"cane"`, altrimenti lancia `AnimaleSconosciuto`.

# Test 2
```java
eq("crea", Zoo.crea("gatto", "Tom").presentati(), "Tom fa miao");
boolean preso = false;
try {
    Zoo.crea("pesce", "Nemo");
} catch (AnimaleSconosciuto e) {
    preso = true;
}
check("sconosciuto", preso, "per un tipo sconosciuto serve AnimaleSconosciuto");
```

# Suggerimenti 2
1. Uno `switch` con `default -> throw new AnimaleSconosciuto(...)`.
2. Il costruttore dell'eccezione chiama `super(msg)`.

# Fase 3
Aggiungi a `Zoo` `static List<Animale> creaTutti(List<String> tipi)`: crea gli animali (nomi `"A1"`, `"A2"`…, numerati solo quelli validi) saltando i tipi sconosciuti.

# Test 3
```java
List<Animale> z = Zoo.creaTutti(List.of("gatto", "pesce", "cane"));
eq("quanti", z.size(), 2);
eq("secondo", z.get(1).presentati(), "A2 fa bau");
```

# Suggerimenti 3
1. Un `try`/`catch` dentro il ciclo.
2. Il nome usa la dimensione della lista + 1.

# Suggerimenti
1. Le figlie chiamano `super(nome)`.
2. `presentati` usa `verso()`.

# Soluzione
```java
import java.util.*;

abstract class Animale {
    String nome;

    Animale(String nome) {
        this.nome = nome;
    }

    abstract String verso();

    String presentati() {
        return nome + " fa " + verso();
    }
}

class Gatto extends Animale {
    Gatto(String nome) { super(nome); }

    @Override
    String verso() { return "miao"; }
}

class Cane extends Animale {
    Cane(String nome) { super(nome); }

    @Override
    String verso() { return "bau"; }
}

class AnimaleSconosciuto extends RuntimeException {
    AnimaleSconosciuto(String msg) { super(msg); }
}

class Zoo {
    static Animale crea(String tipo, String nome) {
        return switch (tipo) {
            case "gatto" -> new Gatto(nome);
            case "cane" -> new Cane(nome);
            default -> throw new AnimaleSconosciuto(tipo);
        };
    }

    static List<Animale> creaTutti(List<String> tipi) {
        List<Animale> r = new ArrayList<>();
        for (String t : tipi) {
            try {
                r.add(crea(t, "A" + (r.size() + 1)));
            } catch (AnimaleSconosciuto e) {
                // saltato
            }
        }
        return r;
    }
}
```
