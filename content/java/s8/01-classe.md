---
title: "Classi e oggetti"
type: code
xp: 25
---

# Spiegazione
Una **classe** è uno stampo; con `new` si creano gli **oggetti**. Il **costruttore** ha il nome della classe e prepara l'oggetto; `this` indica l'oggetto stesso.

```java
class Eroe {
    String nome;
    int vita;

    Eroe(String nome) {
        this.nome = nome;
        this.vita = 100;
    }
}
Eroe ada = new Eroe("Ada");
ada.vita -= 10;
```

# Esempio
```java
class Punto {
    int x, y;
    Punto(int x, int y) { this.x = x; this.y = y; }
}
```

# Esercizio
Crea la classe `Pozione` con i campi `nome`, `potenza` e `usata` (boolean) e il costruttore `Pozione(String nome, int potenza)` (`usata` parte da `false`).

# Codice
```java
class Pozione {
    // scrivi qui
}
```

# Test
```java
Pozione p = new Pozione("cura", 20);
eq("nome", p.nome, "cura");
eq("potenza", p.potenza, 20);
eq("non usata", p.usata, false);
```

# Suggerimenti
1. Il costruttore non ha tipo di ritorno.
2. `this.nome = nome;`

# Soluzione
```java
class Pozione {
    String nome;
    int potenza;
    boolean usata;

    Pozione(String nome, int potenza) {
        this.nome = nome;
        this.potenza = potenza;
        this.usata = false;
    }
}
```
