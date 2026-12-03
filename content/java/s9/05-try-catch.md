---
title: "Gestire gli errori: try e catch"
type: code
xp: 25
---

# Spiegazione
Quando qualcosa va storto Java **lancia un'eccezione**. Con `try`/`catch` la si cattura invece di far fermare il programma:

```java
try {
    int n = Integer.parseInt("ciao");
} catch (NumberFormatException e) {
    System.out.println("non è un numero");
}
```

`finally` (facoltativo) viene eseguito sempre.

# Esempio
```java
try {
    int[] v = new int[2];
    v[5] = 1;
} catch (ArrayIndexOutOfBoundsException e) {
    System.out.println("fuori dall'array");
}
```

# Esercizio
Nella classe `Sicuro` completa `numeroOZero(String testo)`: il numero, oppure 0 se il testo non è valido.

# Codice
```java
class Sicuro {
    static int numeroOZero(String testo) {
        // scrivi qui
        return Integer.parseInt(testo);
    }
}
```

# Test
```java
eq("valido", Sicuro.numeroOZero("42"), 42);
eq("spazi", Sicuro.numeroOZero(" 7 "), 7);
eq("non valido", Sicuro.numeroOZero("abc"), 0);
```

# Suggerimenti
1. `Integer.parseInt` lancia `NumberFormatException`.
2. Nel `catch`, `return 0;`

# Soluzione
```java
class Sicuro {
    static int numeroOZero(String testo) {
        try {
            return Integer.parseInt(testo.strip());
        } catch (NumberFormatException e) {
            return 0;
        }
    }
}
```
