---
title: "Variabili della classe"
type: code
xp: 25
---

# Spiegazione
Una variabile `static` dichiarata nella classe (fuori dai metodi) è **condivisa** e mantiene il valore tra una chiamata e l'altra:

```java
class Contatore {
    static int chiamate = 0;
    static void tocca() { chiamate++; }
}
```

# Esempio
```java
class Punti {
    static int totale = 0;
    static void aggiungi(int n) { totale += n; }
}
```

# Esercizio
Nella classe `Biglietteria` scrivi la variabile `static int prossimo = 100;` e il metodo `static int biglietto()` che restituisce 100, poi 101, 102…

# Codice
```java
class Biglietteria {
    static int biglietto() {
        // scrivi qui
        return 0;
    }
}
```

# Test
```java
int a = Biglietteria.biglietto();
int b = Biglietteria.biglietto();
eq("primo", a, 100);
eq("secondo", b, 101);
eq("prossimo", Biglietteria.prossimo, 102);
```

# Suggerimenti
1. `static int prossimo = 100;` fuori dai metodi.
2. `return prossimo++;`

# Soluzione
```java
class Biglietteria {
    static int prossimo = 100;

    static int biglietto() {
        return prossimo++;
    }
}
```
