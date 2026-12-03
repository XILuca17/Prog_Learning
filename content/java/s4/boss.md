---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per metodi.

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
class Alchimia {
    // scrivi qui i metodi static
}
```

# Fase 1
Nella classe `Alchimia` scrivi `static double converti(double gradi)` (Celsius → Fahrenheit) e `static double converti(double gradi, char verso)` (`'F'` come prima, `'C'` il contrario).

# Test 1
```java
eq("37", Alchimia.converti(37), 98.6);
eq("212 F", Alchimia.converti(212, 'C'), 100.0);
```

# Suggerimenti 1
1. La versione con un solo parametro può chiamare l'altra.
2. Il contrario: `(gradi - 32) * 5 / 9`.

# Fase 2
Aggiungi `static double media(double... valori)` (0 se nessuno).

# Test 2
```java
eq("tre", Alchimia.media(1, 2, 6), 3.0);
eq("nessuno", Alchimia.media(), 0.0);
```

# Suggerimenti 2
1. `valori.length == 0`
2. Somma e dividi.

# Fase 3
Aggiungi `static int mcd(int a, int b)` ricorsivo (Euclide).

# Test 3
```java
eq("12 e 18", Alchimia.mcd(12, 18), 6);
eq("17 e 5", Alchimia.mcd(17, 5), 1);
eq("con 0", Alchimia.mcd(7, 0), 7);
```

# Suggerimenti 3
1. Caso base `b == 0`.
2. `return mcd(b, a % b);`

# Suggerimenti
1. La versione con un solo parametro può chiamare l'altra.
2. Il contrario: `(gradi - 32) * 5 / 9`.

# Soluzione
```java
class Alchimia {
    static double converti(double gradi) {
        return converti(gradi, 'F');
    }

    static double converti(double gradi, char verso) {
        if (verso == 'F') return gradi * 9 / 5 + 32;
        return (gradi - 32) * 5 / 9;
    }

    static double media(double... valori) {
        if (valori.length == 0) return 0;
        double s = 0;
        for (double v : valori) s += v;
        return s / valori.length;
    }

    static int mcd(int a, int b) {
        if (b == 0) return a;
        return mcd(b, a % b);
    }
}
```
