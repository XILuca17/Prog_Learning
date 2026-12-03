---
title: "Costanti con nome: enum"
type: code
xp: 25
---

# Spiegazione
Un `enum` è un tipo con un numero fisso di valori. Può avere campi e metodi; `values()` li elenca e `ordinal()` dà la posizione:

```java
enum Direzione { NORD, EST, SUD, OVEST }

Direzione d = Direzione.EST;
Direzione.values()[(d.ordinal() + 1) % 4]   // SUD
```

# Esempio
```java
enum Semaforo { ROSSO, GIALLO, VERDE }
System.out.println(Semaforo.VERDE.ordinal());
```

# Esercizio
Crea `enum Direzione { NORD, EST, SUD, OVEST }` con i metodi `Direzione destra()` e `Direzione opposta()`.

# Codice
```java
enum Direzione {
    NORD, EST, SUD, OVEST;

    // scrivi qui i metodi
}
```

# Test
```java
eq("nord → est", Direzione.NORD.destra(), Direzione.EST);
eq("ovest → nord", Direzione.OVEST.destra(), Direzione.NORD);
eq("opposta", Direzione.EST.opposta(), Direzione.OVEST);
```

# Suggerimenti
1. Dopo l'elenco dei valori serve un `;` prima dei metodi.
2. `values()[(ordinal() + 1) % 4]`

# Soluzione
```java
enum Direzione {
    NORD, EST, SUD, OVEST;

    Direzione destra() {
        return values()[(ordinal() + 1) % 4];
    }

    Direzione opposta() {
        return values()[(ordinal() + 2) % 4];
    }
}
```
