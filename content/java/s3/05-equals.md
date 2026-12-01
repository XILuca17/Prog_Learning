---
title: equals, hashCode e record
type: bug
xp: 40
---

# Spiegazione
Per confrontare due oggetti "per contenuto" una classe deve ridefinire **`equals`**. E se ridefinisci `equals` devi ridefinire anche **`hashCode`**: oggetti uguali devono avere lo stesso hash, altrimenti `HashSet` e `HashMap` non li trovano.

```java
@Override
public boolean equals(Object o) {
    if (this == o) return true;
    if (!(o instanceof Punto p)) return false;   // pattern matching (Java 16+)
    return x == p.x && y == p.y;
}

@Override
public int hashCode() {
    return Objects.hash(x, y);
}
```

Dal Java 16 c'è una scorciatoia: il **`record`**, una classe immutabile per contenere dati, che genera da sola costruttore, getter, `equals`, `hashCode` e `toString`:

```java
record Punto(int x, int y) {}
Punto p = new Punto(1, 2);
p.x();                         // 1 (getter senza "get")
p.equals(new Punto(1, 2));     // true
p.toString();                  // "Punto[x=1, y=2]"
```

# Esempio
```java
record Intervallo(int da, int a) {
    Intervallo {                                   // costruttore "compatto" per validare
        if (da > a) throw new IllegalArgumentException();
    }
    int lunghezza() { return a - da; }
}
```

# Esercizio
La classe `Posizione` va usata come chiave in un `HashSet`, e `Gemma` deve diventare un record con il valore che non può essere negativo. Correggi i bug.

# Codice
```java
import java.util.*;

class Posizione {
    final int riga, colonna;

    Posizione(int riga, int colonna) {
        this.riga = riga;
        this.colonna = colonna;
    }

    public boolean equals(Posizione o) {
        return riga == o.riga && colonna == o.colonna;
    }
}

class Gemma {
    String colore;
    int valore;
}
```

# Test
```java
Set<Posizione> visitate = new HashSet<>();
visitate.add(new Posizione(1, 2));
visitate.add(new Posizione(1, 2));
eq("niente doppioni", visitate.size(), 1);
check("contiene", visitate.contains(new Posizione(1, 2)), "contains deve usare equals e hashCode");
Object o = new Posizione(3, 3);
check("equals con Object", new Posizione(3, 3).equals(o));
Gemma g = new Gemma("rubino", 50);
eq("getter", g.colore(), "rubino");
eq("uguali", g, new Gemma("rubino", 50));
boolean errore = false;
try { new Gemma("vetro", -1); } catch (IllegalArgumentException e) { errore = true; }
eq("valore negativo", errore, true);
```

# Suggerimenti
1. `equals` deve ricevere un `Object` (altrimenti non ridefinisce, ma aggiunge un metodo diverso): `public boolean equals(Object o)` con `instanceof`.
2. Aggiungi `public int hashCode() { return Objects.hash(riga, colonna); }`.
3. `record Gemma(String colore, int valore) { Gemma { if (valore < 0) throw new IllegalArgumentException("negativo"); } }`

# Soluzione
```java
import java.util.*;

class Posizione {
    final int riga, colonna;

    Posizione(int riga, int colonna) {
        this.riga = riga;
        this.colonna = colonna;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof Posizione p)) return false;
        return riga == p.riga && colonna == p.colonna;
    }

    @Override
    public int hashCode() {
        return Objects.hash(riga, colonna);
    }
}

record Gemma(String colore, int valore) {
    Gemma {
        if (valore < 0) throw new IllegalArgumentException("valore negativo");
    }
}
```
