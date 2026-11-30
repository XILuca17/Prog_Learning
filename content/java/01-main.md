---
title: La classe Main
type: code
xp: 20
---

# Spiegazione
In Java tutto il codice sta dentro una **classe**. Il programma parte dal metodo `main`:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Ciao!");
    }
}
```

- `System.out.println(...)` stampa e va a capo; `System.out.print(...)` non va a capo
- ogni istruzione finisce con `;`
- le stringhe si uniscono con `+`: `"Punti: " + 10`

Non preoccuparti di `public static void` per ora: è la "formula magica" per far partire il programma.

# Esempio
```java
public class Main {
    public static void main(String[] args) {
        int anni = 30;
        System.out.println("Java ha quasi " + anni + " anni");
    }
}
```

# Esercizio
Completa `main` in modo che stampi:

```output
Caffè pronto!
Tazze: 3
```

Per la seconda riga usa una variabile `int tazze = 3;`.

# Codice
```java
public class Main {
    public static void main(String[] args) {
        // scrivi qui
    }
}
```

# Output atteso
```
Caffè pronto!
Tazze: 3
```

# Suggerimenti
1. `System.out.println("Caffè pronto!");`
2. Dichiara `int tazze = 3;` e stampa `"Tazze: " + tazze`.

# Soluzione
```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Caffè pronto!");
        int tazze = 3;
        System.out.println("Tazze: " + tazze);
    }
}
```
