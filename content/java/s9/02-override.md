---
title: "Ridefinire: override e polimorfismo"
type: code
xp: 25
---

# Spiegazione
Una figlia può **ridefinire** un metodo della madre (`@Override`). Una variabile del tipo della madre può contenere una figlia, e viene chiamata la versione giusta (**polimorfismo**):

```java
class Animale { String verso() { return "..."; } }
class Gatto extends Animale {
    @Override
    String verso() { return "miao"; }
}
Animale a = new Gatto();
a.verso();   // "miao"
```

# Esempio
```java
class A { int f() { return 1; } }
class B extends A { @Override int f() { return 2; } }
```

# Esercizio
Data la classe `Nemico` (danno 1), crea `Drago` (danno 10) e `Slime` (danno 1, nome `"slime"`), e la classe `Ondata` con `static int dannoTotale(List<Nemico> v)`.

# Codice
```java
import java.util.*;

class Nemico {
    int danno() { return 1; }
    String nome() { return "nemico"; }
}

// scrivi qui Drago, Slime e Ondata
```

# Test
```java
Nemico d = new Drago();
eq("drago", d.danno(), 10);
eq("slime nome", new Slime().nome(), "slime");
eq("slime danno", new Slime().danno(), 1);
eq("totale", Ondata.dannoTotale(List.of(new Drago(), new Slime(), new Drago())), 21);
```

# Suggerimenti
1. `class Drago extends Nemico` con `@Override int danno()`.
2. Nel totale chiami `n.danno()` senza sapere che nemico è.

# Soluzione
```java
import java.util.*;

class Nemico {
    int danno() { return 1; }
    String nome() { return "nemico"; }
}

class Drago extends Nemico {
    @Override
    int danno() { return 10; }

    @Override
    String nome() { return "drago"; }
}

class Slime extends Nemico {
    @Override
    String nome() { return "slime"; }
}

class Ondata {
    static int dannoTotale(List<Nemico> v) {
        int t = 0;
        for (Nemico n : v) t += n.danno();
        return t;
    }
}
```
