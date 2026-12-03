---
title: "Classi astratte"
type: code
xp: 25
---

# Spiegazione
Una classe `abstract` non si può creare con `new`; i suoi metodi `abstract` non hanno corpo e le figlie **devono** scriverli:

```java
abstract class Forma {
    abstract double area();
    String descrivi() { return "area " + area(); }
}
class Quadrato extends Forma {
    double lato;
    Quadrato(double l) { lato = l; }
    @Override
    double area() { return lato * lato; }
}
```

# Esempio
```java
abstract class Suono {
    abstract String emetti();
}
```

# Esercizio
Data la classe astratta `Forma`, crea `Cerchio` (raggio, area `3.14 * r * r`) e `Rett` (base, altezza) e la classe `Forme` con `static double areaTotale(List<Forma> forme)`.

# Codice
```java
import java.util.*;

abstract class Forma {
    abstract double area();
}

// scrivi qui Cerchio, Rett e Forme
```

# Test
```java
eq("cerchio", new Cerchio(10).area(), 314.0);
eq("totale", Forme.areaTotale(List.of(new Cerchio(10), new Rett(2, 3))), 320.0);
eq("vuoto", Forme.areaTotale(List.of()), 0.0);
```

# Suggerimenti
1. Ogni figlia ha `@Override double area()`.
2. Nel totale: `f.area()`.

# Soluzione
```java
import java.util.*;

abstract class Forma {
    abstract double area();
}

class Cerchio extends Forma {
    double r;

    Cerchio(double r) {
        this.r = r;
    }

    @Override
    double area() {
        return 3.14 * r * r;
    }
}

class Rett extends Forma {
    double b, h;

    Rett(double b, double h) {
        this.b = b;
        this.h = h;
    }

    @Override
    double area() {
        return b * h;
    }
}

class Forme {
    static double areaTotale(List<Forma> forme) {
        double t = 0;
        for (Forma f : forme) t += f.area();
        return t;
    }
}
```
