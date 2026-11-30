---
title: Classi e oggetti
type: order
xp: 30
---

# Spiegazione
Una classe descrive un tipo di oggetto: i suoi **campi** (dati) e i suoi **metodi** (azioni).

```java
class Cane {
    private String nome;          // campo privato

    Cane(String nome) {           // costruttore
        this.nome = nome;
    }

    String abbaia() {             // metodo
        return nome + ": Bau!";
    }
}

Cane c = new Cane("Fido");
```

`private` nasconde il campo: da fuori si usa solo tramite i metodi (**incapsulamento**).

# Esempio
```java
class Punto {
    int x, y;
    Punto(int x, int y) { this.x = x; this.y = y; }
    int distanzaManhattan() { return Math.abs(x) + Math.abs(y); }
}
```

# Esercizio
Riordina le righe della classe `Lampadina`: parte spenta, `premi()` la accende se è spenta e la spegne se è accesa, `accesa()` dice com'è.

# Codice
```java
class Lampadina {
    private boolean accesa = false;

    void premi() {
        accesa = !accesa;
    }

    boolean accesa() {
        return accesa;
    }
}
```

# Test
```java
Lampadina l = new Lampadina();
eq("parte spenta", l.accesa(), false);
l.premi();
eq("accesa", l.accesa(), true);
l.premi();
eq("spenta di nuovo", l.accesa(), false);
```

# Suggerimenti
1. Prima la dichiarazione della classe, poi il campo `accesa`.
2. `!accesa` è il contrario del valore attuale.
3. L'ultima riga è la `}` che chiude la classe.

# Soluzione
```java
class Lampadina {
    private boolean accesa = false;

    void premi() {
        accesa = !accesa;
    }

    boolean accesa() {
        return accesa;
    }
}
```
