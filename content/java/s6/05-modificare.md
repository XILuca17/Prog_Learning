---
title: "Modificare una lista"
type: code
xp: 25
---

# Spiegazione
```java
lista.add(0, x);         // inserisce in testa
lista.remove(0);         // toglie il primo (per indice)
lista.set(1, y);         // sostituisce
lista.indexOf(x)         // posizione o -1
```

Attenzione: con una `List<Integer>`, `remove(3)` toglie l'elemento in **posizione** 3; per togliere il **valore** 3 serve `remove(Integer.valueOf(3))`.

# Esempio
```java
List<String> c = new ArrayList<>(List.of("Ada", "Bob"));
c.add(0, "Zoe");
System.out.println(c);
```

# Esercizio
Nella classe `Liste` completa `turno(List<String> coda, String nuovo)`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce.

# Codice
```java
import java.util.*;

class Liste {
    static String turno(List<String> coda, String nuovo) {
        // scrivi qui
        return "";
    }
}
```

# Test
```java
List<String> c = new ArrayList<>(List.of("Ada", "Bob"));
eq("esce il primo", Liste.turno(c, "Cid"), "Ada");
eq("coda", c, List.of("Bob", "Cid"));
```

# Suggerimenti
1. `coda.add(nuovo);`
2. `remove(0)` restituisce l'elemento tolto.

# Soluzione
```java
import java.util.*;

class Liste {
    static String turno(List<String> coda, String nuovo) {
        coda.add(nuovo);
        return coda.remove(0);
    }
}
```
