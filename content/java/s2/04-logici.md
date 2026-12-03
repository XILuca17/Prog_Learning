---
title: "Combinare condizioni"
type: code
xp: 25
---

# Spiegazione
`&&` (e), `||` (o), `!` (non):

```java
if (eta >= 12 && biglietto) { ... }
if (!piove) { ... }
```

# Esempio
```java
boolean pioggia = false;
System.out.println(!pioggia);
```

# Esercizio
Nella classe `Regole` completa `puoEntrare(int eta, boolean biglietto)`: vero se l'età è almeno 12 **e** c'è il biglietto, oppure se l'età è almeno 65.

# Codice
```java
class Regole {
    static boolean puoEntrare(int eta, boolean biglietto) {
        // scrivi qui
        return false;
    }
}
```

# Test
```java
eq("ragazzo con biglietto", Regole.puoEntrare(14, true), true);
eq("ragazzo senza", Regole.puoEntrare(14, false), false);
eq("bambino", Regole.puoEntrare(8, true), false);
eq("anziano", Regole.puoEntrare(70, false), true);
```

# Suggerimenti
1. Due casi uniti da `||`.
2. Restituisci direttamente l'espressione.

# Soluzione
```java
class Regole {
    static boolean puoEntrare(int eta, boolean biglietto) {
        return (eta >= 12 && biglietto) || eta >= 65;
    }
}
```
