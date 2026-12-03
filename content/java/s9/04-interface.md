---
title: "Interfacce"
type: code
xp: 25
---

# Spiegazione
Un'**interfaccia** elenca dei metodi che una classe promette di avere (`implements`). Una classe può implementarne **più** di una.

```java
interface Volante {
    String vola();
}
class Drago implements Volante {
    public String vola() { return "il drago vola"; }
}
```

I metodi di un'interfaccia sono `public`: anche nella classe vanno dichiarati `public`.

# Esempio
```java
interface Saluto {
    String ciao();
}
class Gatto implements Saluto {
    public String ciao() { return "miao"; }
}
```

# Esercizio
Crea l'interfaccia `Incantesimo` con `int costo()` e `String nome()`, le classi `Fuoco` (costo 5, nome `"fuoco"`) e `Gelo` (costo 3, `"gelo"`), e la classe `Grimorio` con `static int costoTotale(List<Incantesimo> v)`.

# Codice
```java
import java.util.*;

// scrivi qui l'interfaccia, le classi e Grimorio
```

# Test
```java
Incantesimo i = new Fuoco();
eq("fuoco", i.costo(), 5);
eq("gelo nome", new Gelo().nome(), "gelo");
eq("totale", Grimorio.costoTotale(List.of(new Fuoco(), new Gelo(), new Gelo())), 11);
```

# Suggerimenti
1. `class Fuoco implements Incantesimo`
2. I metodi implementati sono `public`.

# Soluzione
```java
import java.util.*;

interface Incantesimo {
    int costo();
    String nome();
}

class Fuoco implements Incantesimo {
    public int costo() { return 5; }
    public String nome() { return "fuoco"; }
}

class Gelo implements Incantesimo {
    public int costo() { return 3; }
    public String nome() { return "gelo"; }
}

class Grimorio {
    static int costoTotale(List<Incantesimo> v) {
        int t = 0;
        for (Incantesimo i : v) t += i.costo();
        return t;
    }
}
```
