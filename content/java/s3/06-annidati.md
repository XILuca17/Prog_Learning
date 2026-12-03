---
title: "Cicli annidati"
type: code
xp: 25
---

# Spiegazione
```java
for (int r = 1; r <= 2; r++) {
    for (int c = 1; c <= 3; c++) System.out.print(r * c + " ");
    System.out.println();
}
```

# Esempio
```java
for (int i = 1; i <= 3; i++) System.out.println("*".repeat(i));
```

# Esercizio
Nel `main` stampa la piramide rovesciata di 4 righe (`****`, `***`, `**`, `*`) con **due cicli annidati** (senza `repeat`).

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
check("output", OUTPUT.equals("****\n***\n**\n*\n"), "atteso:\n****\n***\n**\n*\n");
```

# Suggerimenti
1. Il ciclo esterno scende da 4 a 1.
2. Quello interno stampa `*` con `print` (senza a capo).

# Soluzione
```java
public class Main {
    public static void main(String[] args) {
        for (int r = 4; r >= 1; r--) {
            for (int c = 0; c < r; c++) {
                System.out.print("*");
            }
            System.out.println();
        }
    }
}
```
