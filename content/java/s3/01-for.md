---
title: "Il ciclo for"
type: code
xp: 25
---

# Spiegazione
```java
for (int i = 0; i < 3; i++) {
    System.out.println("giro " + i);
}
```

# Esempio
```java
for (int i = 1; i <= 3; i++) System.out.println(i * 10);
```

# Esercizio
Nel `main`, stampa i numeri da 1 a 5, uno per riga.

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
check("output", OUTPUT.equals("1\n2\n3\n4\n5\n"), "atteso:\n1\n2\n3\n4\n5\n");
```

# Suggerimenti
1. `for (int i = 1; i <= 5; i++)`
2. `System.out.println(i);`

# Soluzione
```java
public class Main {
    public static void main(String[] args) {
        for (int i = 1; i <= 5; i++) {
            System.out.println(i);
        }
    }
}
```
