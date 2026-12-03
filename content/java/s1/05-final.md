---
title: "Costanti: final"
type: code
xp: 25
---

# Spiegazione
Una variabile `final` non può più cambiare. Le costanti della classe si scrivono `static final`, con il nome in MAIUSCOLO:

```java
class Gioco {
    static final int VITA_MASSIMA = 100;
}
```

# Esempio
```java
final double PI = 3.14159;
System.out.println(2 * PI);
```

# Esercizio
Nella classe `Tempo` dichiara `static final int SECONDI_ORA = 3600;` e completa `secondi(int ore, int minuti)` usandola.

# Codice
```java
class Tempo {
    static int secondi(int ore, int minuti) {
        // scrivi qui
        return 0;
    }
}
```

# Test
```java
eq("costante", Tempo.SECONDI_ORA, 3600);
eq("1h30", Tempo.secondi(1, 30), 5400);
eq("0h1", Tempo.secondi(0, 1), 60);
```

# Suggerimenti
1. `static final int SECONDI_ORA = 3600;` dentro la classe.
2. Un minuto sono 60 secondi.

# Soluzione
```java
class Tempo {
    static final int SECONDI_ORA = 3600;

    static int secondi(int ore, int minuti) {
        return ore * SECONDI_ORA + minuti * 60;
    }
}
```
