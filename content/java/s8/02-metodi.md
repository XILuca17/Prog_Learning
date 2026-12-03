---
title: "Metodi degli oggetti"
type: code
xp: 25
---

# Spiegazione
I metodi **senza** `static` lavorano sull'oggetto e ne usano i campi:

```java
class Rettangolo {
    int base, altezza;
    Rettangolo(int b, int h) { base = b; altezza = h; }
    int area() { return base * altezza; }
}
new Rettangolo(3, 4).area()   // 12
```

# Esempio
```java
class Contatore {
    int n;
    void incrementa() { n++; }
}
```

# Esercizio
Crea la classe `Rettangolo` (costruttore con base e altezza) con i metodi `area()`, `perimetro()` e `quadrato()`.

# Codice
```java
class Rettangolo {
    // scrivi qui
}
```

# Test
```java
Rettangolo r = new Rettangolo(3, 4);
eq("area", r.area(), 12);
eq("perimetro", r.perimetro(), 14);
eq("non quadrato", r.quadrato(), false);
eq("quadrato", new Rettangolo(2, 2).quadrato(), true);
```

# Suggerimenti
1. Niente `static` nei metodi.
2. Usano direttamente `base` e `altezza`.

# Soluzione
```java
class Rettangolo {
    int base, altezza;

    Rettangolo(int base, int altezza) {
        this.base = base;
        this.altezza = altezza;
    }

    int area() {
        return base * altezza;
    }

    int perimetro() {
        return 2 * (base + altezza);
    }

    boolean quadrato() {
        return base == altezza;
    }
}
```
