---
title: Interfacce
type: fill
xp: 35
---

# Spiegazione
Un'**interfaccia** è un contratto: elenca i metodi che una classe promette di avere. Una classe può implementare **tante** interfacce (mentre può estendere una sola classe).

```java
interface Volante {
    int altezzaMassima();                     // astratto
    default String decolla() {                // metodo con implementazione di default
        return "Decollo fino a " + altezzaMassima() + " m";
    }
}

interface Nuotatore {
    int profondita();
}

class Anatra implements Volante, Nuotatore {
    public int altezzaMassima() { return 300; }   // i metodi delle interfacce sono public
    public int profondita() { return 2; }
}
```

Interfacce famose della libreria standard: `Comparable<T>` (ordine naturale, metodo `compareTo`), `Comparator<T>`, `Runnable`, `Iterable<T>` (permette il for-each).

# Esempio
```java
class Moneta implements Comparable<Moneta> {
    int cent;
    public int compareTo(Moneta o) { return Integer.compare(cent, o.cent); }
}
```

# Esercizio
Completa: `Carta` implementa `Comparable` (ordine per valore, poi per seme) e l'interfaccia `Descrivibile`, che ha un metodo default `etichetta()` che mette il nome tra parentesi quadre.

# Codice
```java
import java.util.*;

interface Descrivibile {
    String nome();
    ___ String etichetta() {
        return "[" + nome() + "]";
    }
}

class Carta ___ Comparable<Carta>, Descrivibile {
    final int valore;
    final String seme;

    Carta(int valore, String seme) {
        this.valore = valore;
        this.seme = seme;
    }

    public String nome() {
        return valore + " di " + seme;
    }

    public int ___(Carta o) {
        if (valore != o.valore) return Integer.compare(valore, o.valore);
        return seme.compareTo(o.seme);
    }
}
```

# Test
```java
List<Carta> mano = new ArrayList<>(List.of(new Carta(7, "spade"), new Carta(1, "coppe"), new Carta(7, "bastoni")));
Collections.sort(mano);
eq("prima", mano.get(0).nome(), "1 di coppe");
eq("parità di valore", mano.get(1).nome(), "7 di bastoni");
Descrivibile d = mano.get(2);
eq("etichetta", d.etichetta(), "[7 di spade]");
check("confronto", new Carta(3, "oro").compareTo(new Carta(5, "oro")) < 0);
```

# Suggerimenti
1. Un metodo con implementazione in un'interfaccia si dichiara `default`.
2. Una classe **implementa** un'interfaccia con `implements`.
3. Il metodo richiesto da `Comparable` è `compareTo`.

# Soluzione
```java
import java.util.*;

interface Descrivibile {
    String nome();
    default String etichetta() {
        return "[" + nome() + "]";
    }
}

class Carta implements Comparable<Carta>, Descrivibile {
    final int valore;
    final String seme;

    Carta(int valore, String seme) {
        this.valore = valore;
        this.seme = seme;
    }

    public String nome() {
        return valore + " di " + seme;
    }

    public int compareTo(Carta o) {
        if (valore != o.valore) return Integer.compare(valore, o.valore);
        return seme.compareTo(o.seme);
    }
}
```
