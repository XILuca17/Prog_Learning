---
title: "Divisione intera e cast"
type: code
xp: 25
---

# Spiegazione
Tra due `int`, `/` è una divisione **intera** e `%` dà il resto. Per i decimali serve un `double`: si converte con un **cast** `(double)`.

Un **metodo** `static` è una funzione della classe; si chiama con `NomeClasse.metodo(...)`:

```java
class Conti {
    static double media(int a, int b) {
        return (double) (a + b) / 2;
    }
}
Conti.media(3, 4)   // 3.5
```

# Esempio
```java
System.out.println(17 / 5 + " " + 17 % 5 + " " + 17 / 5.0);
```

# Esercizio
Nella classe `Conti` completa `minutiAvanzati(int totale)` (i minuti che restano tolte le ore piene) e `media(int a, int b)` (con la virgola).

# Codice
```java
class Conti {
    static int minutiAvanzati(int totale) {
        // scrivi qui
        return -1;
    }

    static double media(int a, int b) {
        // scrivi qui
        return 0;
    }
}
```

# Test
```java
eq("135 minuti", Conti.minutiAvanzati(135), 15);
eq("60 minuti", Conti.minutiAvanzati(60), 0);
eq("media 3 e 4", Conti.media(3, 4), 3.5);
```

# Suggerimenti
1. `totale % 60`
2. `(double) (a + b) / 2`

# Soluzione
```java
class Conti {
    static int minutiAvanzati(int totale) {
        return totale % 60;
    }

    static double media(int a, int b) {
        return (double) (a + b) / 2;
    }
}
```
