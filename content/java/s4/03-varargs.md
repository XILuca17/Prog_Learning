---
title: "Quanti argomenti vuoi: varargs"
type: code
xp: 25
---

# Spiegazione
Con `...` un metodo accetta **quanti argomenti vuoi** dello stesso tipo; dentro, sono un array:

```java
static int somma(int... numeri) {
    int t = 0;
    for (int n : numeri) t += n;
    return t;
}
somma(1, 2, 3);   // 6
somma();          // 0
```

# Esempio
```java
static void saluta(String... nomi) {
    for (String n : nomi) System.out.println("Ciao " + n);
}
```

# Esercizio
Nella classe `Num` scrivi `static int massimo(int primo, int... altri)`.

# Codice
```java
class Num {
    // scrivi qui il metodo massimo
}
```

# Test
```java
eq("tre numeri", Num.massimo(3, 9, 2), 9);
eq("uno solo", Num.massimo(-4), -4);
```

# Suggerimenti
1. `altri` è un `int[]`.
2. Parti da `m = primo`.

# Soluzione
```java
class Num {
    static int massimo(int primo, int... altri) {
        int m = primo;
        for (int n : altri) {
            if (n > m) m = n;
        }
        return m;
    }
}
```
