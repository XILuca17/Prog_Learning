---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Ogni fase richiede un ciclo diverso.

# Esempio
```java
public class Main {
    public static void main(String[] args) {
        // scrivi qui
    }
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```java
class Torre {
    // scrivi qui i metodi static
}
```

# Fase 1
Nella classe `Torre` scrivi `static long fattoriale(int n)`.

# Test 1
```java
eq("5!", Torre.fattoriale(5), 120L);
eq("0!", Torre.fattoriale(0), 1L);
eq("15!", Torre.fattoriale(15), 1307674368000L);
```

# Suggerimenti 1
1. Accumulatore `long r = 1;`
2. `for (int i = 2; i <= n; i++)`

# Fase 2
Aggiungi `static int scale(int piani)`: quante scale se ognuna sale 3 piani (con `while`).

# Test 2
```java
eq("10 piani", Torre.scale(10), 4);
eq("9 piani", Torre.scale(9), 3);
eq("0", Torre.scale(0), 0);
```

# Suggerimenti 2
1. Due contatori.
2. `while (saliti < piani)`

# Fase 3
Aggiungi `static boolean primo(int n)`.

# Test 3
```java
eq("2", Torre.primo(2), true);
eq("97", Torre.primo(97), true);
eq("91", Torre.primo(91), false);
eq("1", Torre.primo(1), false);
```

# Suggerimenti 3
1. Minori di 2: falso.
2. Prova i divisori finché `d * d <= n`.

# Suggerimenti
1. Accumulatore `long r = 1;`
2. `for (int i = 2; i <= n; i++)`

# Soluzione
```java
class Torre {
    static long fattoriale(int n) {
        long r = 1;
        for (int i = 2; i <= n; i++) r *= i;
        return r;
    }

    static int scale(int piani) {
        int saliti = 0, n = 0;
        while (saliti < piani) {
            saliti += 3;
            n++;
        }
        return n;
    }

    static boolean primo(int n) {
        if (n < 2) return false;
        for (int d = 2; d * d <= n; d++) {
            if (n % d == 0) return false;
        }
        return true;
    }
}
```
