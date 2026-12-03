---
title: "Generics"
type: code
xp: 25
---

# Spiegazione
I **generics** rendono una classe o un metodo valido per qualsiasi tipo, indicato tra `< >` (come `List<String>`):

```java
class Scatola<T> {
    private T contenuto;
    Scatola(T c) { contenuto = c; }
    T apri() { return contenuto; }
}

static <T> T primo(List<T> v) { return v.get(0); }
```

# Esempio
```java
class Coppia<A, B> {
    A primo;
    B secondo;
    Coppia(A a, B b) { primo = a; secondo = b; }
}
```

# Esercizio
Crea la classe generica `Pila<T>` con `void metti(T x)`, `T togli()` (l'ultimo messo), `boolean vuota()` e `int quanti()`, usando una `ArrayList` privata.

# Codice
```java
import java.util.*;

class Pila<T> {
    // scrivi qui
}
```

# Test
```java
Pila<Integer> p = new Pila<>();
p.metti(1);
p.metti(2);
p.metti(3);
eq("quanti", p.quanti(), 3);
eq("ultimo", p.togli(), 3);
Pila<String> s = new Pila<>();
s.metti("a");
eq("string", s.togli(), "a");
eq("vuota", s.vuota(), true);
```

# Suggerimenti
1. `class Pila<T> { private final List<T> dati = new ArrayList<>(); ... }`
2. `dati.remove(dati.size() - 1)` toglie e restituisce l'ultimo.

# Soluzione
```java
import java.util.*;

class Pila<T> {
    private final List<T> dati = new ArrayList<>();

    void metti(T x) {
        dati.add(x);
    }

    T togli() {
        return dati.remove(dati.size() - 1);
    }

    boolean vuota() {
        return dati.isEmpty();
    }

    int quanti() {
        return dati.size();
    }
}
```
