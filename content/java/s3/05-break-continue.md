---
title: "break e continue"
type: code
xp: 25
---

# Spiegazione
- `break` esce dal ciclo
- `continue` salta al giro dopo

# Esempio
```java
for (int i = 1; i <= 10; i++) {
    if (i % 2 == 0) continue;
    if (i > 7) break;
    System.out.print(i + " ");
}
```

# Esercizio
Nella classe `Cicli` completa `primoDivisore(int n)`: il più piccolo divisore di n maggiore di 1 (per un primo è n). Usa `break`.

# Codice
```java
class Cicli {
    static int primoDivisore(int n) {
        // scrivi qui
        return 0;
    }
}
```

# Test
```java
eq("91", Cicli.primoDivisore(91), 7);
eq("primo", Cicli.primoDivisore(13), 13);
eq("pari", Cicli.primoDivisore(100), 2);
```

# Suggerimenti
1. Dichiara `d` fuori dal `for`.
2. Appena `n % d == 0`, `break`.

# Soluzione
```java
class Cicli {
    static int primoDivisore(int n) {
        int d;
        for (d = 2; d < n; d++) {
            if (n % d == 0) break;
        }
        return d;
    }
}
```
