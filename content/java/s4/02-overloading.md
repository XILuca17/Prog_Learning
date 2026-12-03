---
title: "Stesso nome, parametri diversi"
type: code
xp: 25
---

# Spiegazione
Più metodi possono avere lo **stesso nome** se i parametri sono diversi (*overloading*): Java sceglie quello giusto.

```java
static int doppio(int x) { return x * 2; }
static String doppio(String s) { return s + s; }
```

# Esempio
```java
static double area(double r) { return 3.14 * r * r; }
static double area(double b, double h) { return b * h; }
```

# Esercizio
Nella classe `Descr` scrivi tre metodi `descrivi`: con un `int` → `"intero 5"`, con un `double` → `"decimale"`, con un `boolean` → `"vero"` o `"falso"`.

# Codice
```java
class Descr {
    // scrivi qui i tre metodi descrivi
}
```

# Test
```java
eq("int", Descr.descrivi(5), "intero 5");
eq("double", Descr.descrivi(2.5), "decimale");
eq("boolean", Descr.descrivi(true), "vero");
eq("falso", Descr.descrivi(false), "falso");
```

# Suggerimenti
1. Tre metodi con lo stesso nome.
2. Il tipo del parametro li distingue.

# Soluzione
```java
class Descr {
    static String descrivi(int n) {
        return "intero " + n;
    }

    static String descrivi(double d) {
        return "decimale";
    }

    static String descrivi(boolean b) {
        return b ? "vero" : "falso";
    }
}
```
