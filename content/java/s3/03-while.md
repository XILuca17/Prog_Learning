---
title: "Finché è vero: while"
type: code
xp: 25
---

# Spiegazione
```java
int n = 1;
while (n < 100) n *= 2;
```

# Esempio
```java
int vite = 3;
while (vite > 0) {
    System.out.println(vite);
    vite--;
}
```

# Esercizio
Nella classe `Cicli` completa `anniPerRaddoppio(double soldi)`: ogni anno +10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?

# Codice
```java
class Cicli {
    static int anniPerRaddoppio(double soldi) {
        // scrivi qui
        return 0;
    }
}
```

# Test
```java
eq("da 100", Cicli.anniPerRaddoppio(100), 8);
eq("da 1", Cicli.anniPerRaddoppio(1), 8);
```

# Suggerimenti
1. Salva l'obiettivo prima del ciclo.
2. `while (soldi < obiettivo)`

# Soluzione
```java
class Cicli {
    static int anniPerRaddoppio(double soldi) {
        double obiettivo = soldi * 2;
        int anni = 0;
        while (soldi < obiettivo) {
            soldi *= 1.1;
            anni++;
        }
        return anni;
    }
}
```
