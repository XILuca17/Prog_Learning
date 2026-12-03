---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi rispetta le regole.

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
class Ponte {
    // scrivi qui i metodi static
}
```

# Fase 1
Nella classe `Ponte` scrivi `static int pedaggio(int eta)`: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.

# Test 1
```java
eq("bambino", Ponte.pedaggio(6), 0);
eq("adulto", Ponte.pedaggio(30), 5);
eq("10 anni", Ponte.pedaggio(10), 5);
eq("anziano", Ponte.pedaggio(70), 2);
```

# Suggerimenti 1
1. Una catena di `if` / `else if`.
2. Attenzione ai confini.

# Fase 2
Aggiungi `static boolean puoPassare(int eta, int monete)`.

# Test 2
```java
eq("bastano", Ponte.puoPassare(30, 5), true);
eq("non bastano", Ponte.puoPassare(30, 4), false);
```

# Suggerimenti 2
1. `return monete >= pedaggio(eta);`
2. Riusa `pedaggio`.

# Fase 3
Aggiungi `static String messaggio(int eta, int monete)`: `"Passa pure"` oppure `"Ti mancano N monete"`.

# Test 3
```java
eq("passa", Ponte.messaggio(30, 9), "Passa pure");
eq("mancano", Ponte.messaggio(30, 2), "Ti mancano 3 monete");
```

# Suggerimenti 3
1. Un ternario con `puoPassare`.
2. `"Ti mancano " + (pedaggio(eta) - monete) + " monete"`

# Suggerimenti
1. Una catena di `if` / `else if`.
2. Attenzione ai confini.

# Soluzione
```java
class Ponte {
    static int pedaggio(int eta) {
        if (eta < 10) return 0;
        else if (eta >= 65) return 2;
        return 5;
    }

    static boolean puoPassare(int eta, int monete) {
        return monete >= pedaggio(eta);
    }

    static String messaggio(int eta, int monete) {
        return puoPassare(eta, monete) ? "Passa pure" : "Ti mancano " + (pedaggio(eta) - monete) + " monete";
    }
}
```
