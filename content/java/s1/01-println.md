---
title: "Il primo programma"
type: code
xp: 25
---

# Spiegazione
In Java tutto vive dentro una **classe**. Il programma parte dal metodo `main`; per stampare si usa `System.out.println`, che va a capo da solo:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Ciao!");
    }
}
```

Ogni istruzione finisce con `;`.

# Esempio
```java
System.out.println("Benvenuto in PixelCode");
System.out.println(3 * 7);
```

# Esercizio
Stampa due righe: `Ciao, mondo!` e poi `Il risultato è 21` (calcola `3 * 7` nel codice, unendolo al testo con `+`).

# Codice
```java
public class Main {
    public static void main(String[] args) {
        // scrivi qui
    }
}
```

# Test
```java
check("output", OUTPUT.equals("Ciao, mondo!\nIl risultato è 21\n"), "atteso:\nCiao, mondo!\nIl risultato è 21\n");
```

# Suggerimenti
1. `System.out.println("Il risultato è " + 3 * 7);`
2. Il `+` tra testo e numero unisce.

# Soluzione
```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Ciao, mondo!");
        System.out.println("Il risultato è " + 3 * 7);
    }
}
```
