---
title: "Ereditarietà: extends e super"
type: code
xp: 25
---

# Spiegazione
Con `extends` una classe eredita campi e metodi; `super(...)` chiama il costruttore della madre:

```java
class Personaggio {
    String nome;
    Personaggio(String nome) { this.nome = nome; }
    String saluta() { return "Ciao, sono " + nome; }
}

class Mago extends Personaggio {
    int mana = 50;
    Mago(String nome) { super(nome); }
}
```

# Esempio
```java
class Animale { int zampe = 4; }
class Gatto extends Animale { boolean fusa = true; }
```

# Esercizio
Data la classe `Personaggio`, crea `Mago` con `mana` (parte da 50) e il metodo `boolean incanta(int costo)`.

# Codice
```java
class Personaggio {
    String nome;

    Personaggio(String nome) {
        this.nome = nome;
    }

    String saluta() {
        return "Ciao, sono " + nome;
    }
}

// scrivi qui la classe Mago
```

# Test
```java
Mago m = new Mago("Merlo");
eq("saluta ereditato", m.saluta(), "Ciao, sono Merlo");
eq("incanta", m.incanta(20), true);
eq("mana", m.mana, 30);
eq("non basta", m.incanta(40), false);
check("è un Personaggio", m instanceof Personaggio);
```

# Suggerimenti
1. `class Mago extends Personaggio`
2. Il costruttore inizia con `super(nome);`

# Soluzione
```java
class Personaggio {
    String nome;

    Personaggio(String nome) {
        this.nome = nome;
    }

    String saluta() {
        return "Ciao, sono " + nome;
    }
}

class Mago extends Personaggio {
    int mana = 50;

    Mago(String nome) {
        super(nome);
    }

    boolean incanta(int costo) {
        if (costo > mana) return false;
        mana -= costo;
        return true;
    }
}
```
