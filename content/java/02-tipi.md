---
title: Tipi primitivi e String
type: predict
xp: 20
---

# Spiegazione
Java vuole sapere il **tipo** di ogni variabile:

- `int` interi, `double` numeri con la virgola, `boolean` vero/falso, `char` un carattere
- `String` per il testo (con la S maiuscola: è una classe!)

Come in altri linguaggi, la divisione tra interi è **intera**. E occhio a `+`: da sinistra a destra, appena incontra una stringa inizia a **unire** invece che sommare.

```java
System.out.println(1 + 2 + "3");   // "33"
System.out.println("1" + 2 + 3);   // "123"
```

# Esempio
```java
double media = 7 / 2;      // 3.0 (prima divisione intera, poi diventa double)
double vera = 7 / 2.0;     // 3.5
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```java
public class Main {
    public static void main(String[] args) {
        int a = 9;
        int b = 2;
        System.out.println(a / b);
        System.out.println(a / (double) b);
        System.out.println(a + b + "!");
        System.out.println("!" + a + b);
        String s = "Java";
        System.out.println(s.length() + " " + s.toUpperCase() + " " + s.charAt(0));
    }
}
```

# Suggerimenti
1. 9 / 2 tra interi fa 4; convertendo uno dei due in `double` fa 4.5.
2. `a + b + "!"`: prima somma (11), poi unisce. `"!" + a + b`: unisce subito, da sinistra.
3. `charAt(0)` è il primo carattere.

# Soluzione
```
4
4.5
11!
!92
4 JAVA J
```
