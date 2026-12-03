---
title: "Uguaglianza: equals"
type: code
xp: 25
---

# Spiegazione
Come per le stringhe, `==` tra oggetti controlla se sono **lo stesso** oggetto. Per confrontare il contenuto si ridefinisce `equals` (e insieme `hashCode`, per farli funzionare nelle mappe e negli insiemi):

```java
@Override
public boolean equals(Object o) {
    if (!(o instanceof Punto p)) return false;
    return x == p.x && y == p.y;
}

@Override
public int hashCode() {
    return Objects.hash(x, y);
}
```

# Esempio
```java
Object o = "ciao";
if (o instanceof String s) System.out.println(s.length());
```

# Esercizio
Crea la classe `Carta` con `valore` (int) e `seme` (String), costruttore, `equals` e `hashCode`.

# Codice
```java
import java.util.*;

class Carta {
    // scrivi qui
}
```

# Test
```java
check("uguali", new Carta(7, "cuori").equals(new Carta(7, "cuori")), "stessa carta");
check("diverse", !new Carta(7, "cuori").equals(new Carta(7, "picche")), "seme diverso");
Set<Carta> s = new HashSet<>(List.of(new Carta(1, "fiori"), new Carta(1, "fiori")));
eq("nel set", s.size(), 1);
```

# Suggerimenti
1. `if (!(o instanceof Carta c)) return false;`
2. Le `String` si confrontano con `equals`.

# Soluzione
```java
import java.util.*;

class Carta {
    int valore;
    String seme;

    Carta(int valore, String seme) {
        this.valore = valore;
        this.seme = seme;
    }

    @Override
    public boolean equals(Object o) {
        if (!(o instanceof Carta c)) return false;
        return valore == c.valore && seme.equals(c.seme);
    }

    @Override
    public int hashCode() {
        return Objects.hash(valore, seme);
    }
}
```
