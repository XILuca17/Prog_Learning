---
title: "Almeno una volta: do-while"
type: code
xp: 25
---

# Spiegazione
`do { ... } while (condizione);` esegue il blocco **almeno una volta**:

```java
int n = 0;
do {
    n++;
} while (n < 3);
```

# Esempio
```java
int x = 10;
do {
    System.out.println("eseguito");
} while (x < 5);
```

# Esercizio
Nella classe `Cicli` completa `sommaCifre(int n)` con un `do-while` (per 0 dà 0).

# Codice
```java
class Cicli {
    static int sommaCifre(int n) {
        // scrivi qui
        return -1;
    }
}
```

# Test
```java
eq("2024", Cicli.sommaCifre(2024), 8);
eq("999", Cicli.sommaCifre(999), 27);
eq("0", Cicli.sommaCifre(0), 0);
```

# Suggerimenti
1. `s += n % 10;` poi `n /= 10;`
2. Ricorda il `;` dopo il `while`.

# Soluzione
```java
class Cicli {
    static int sommaCifre(int n) {
        int s = 0;
        do {
            s += n % 10;
            n /= 10;
        } while (n > 0);
        return s;
    }
}
```
