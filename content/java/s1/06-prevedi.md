---
title: "Leggere il codice"
type: predict
xp: 20
---

# Spiegazione
Ricorda: tra interi `/` è intera; `print` non va a capo; `+` tra testo e numeri si legge **da sinistra**: `"a" + 1 + 2` è `"a12"`, ma `1 + 2 + "a"` è `"3a"`.

# Esempio
```java
System.out.print("a");
System.out.println("b");
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```java
public class Main {
    public static void main(String[] args) {
        int x = 7, y = 2;
        System.out.println(x / y);
        System.out.println(x % y);
        System.out.println((double) x / y);
        System.out.println("r" + x + y);
        System.out.println(x + y + "r");
        System.out.print("A");
        System.out.println("B");
    }
}
```

# Suggerimenti
1. `"r" + 7 + 2` diventa `"r72"`.
2. `7 + 2 + "r"` diventa `"9r"`.

# Soluzione
```
3
1
3.5
r72
9r
AB
```
