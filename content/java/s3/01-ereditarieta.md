---
title: Ereditarietà e classi astratte
type: code
xp: 35
---

# Spiegazione
Con `extends` una classe **eredita** campi e metodi da un'altra e può ridefinirli (`@Override`):

```java
abstract class Personaggio {             // abstract: non si può istanziare
    protected final String nome;         // protected: visibile alle sottoclassi
    protected int vita;

    Personaggio(String nome, int vita) {
        this.nome = nome;
        this.vita = vita;
    }

    abstract int attacco();              // ogni sottoclasse DEVE implementarlo

    String scheda() { return nome + " (" + vita + ")"; }
}

class Mago extends Personaggio {
    Mago(String nome) { super(nome, 60); }   // super(...) chiama il costruttore del padre
    @Override int attacco() { return 15; }
}
```

In Java tutti i metodi (non `static`, non `private`, non `final`) sono **polimorfici**: con una variabile di tipo `Personaggio` che contiene un `Mago` si esegue il metodo del `Mago`. Una classe può estendere **una sola** classe; `final class` impedisce di estenderla.

# Esempio
```java
Personaggio p = new Mago("Merlo");
p.attacco();   // 15
```

# Esercizio
Crea la classe astratta `Veicolo` (campo `nome`, metodo astratto `int ruote()`, metodo `double pedaggio()` che vale `ruote() * 1.5`) e le sottoclassi:

- `Bici` (2 ruote, pedaggio **sempre 0**)
- `Auto` (4 ruote)
- `Camion(int assi)` (2 ruote per asse, e il pedaggio del padre **più 10**)

Ogni veicolo ha `String descrivi()` che restituisce `nome + ": " + ruote() + " ruote"`. Il nome è passato al costruttore.

# Codice
```java
// scrivi qui
```

# Test
```java
Veicolo b = new Bici("BMX");
Veicolo a = new Auto("Utilitaria");
Veicolo c = new Camion("Tir", 3);
eq("ruote bici", b.ruote(), 2);
eq("pedaggio bici", b.pedaggio(), 0.0);
eq("pedaggio auto", a.pedaggio(), 6.0);
eq("ruote camion", c.ruote(), 6);
eq("pedaggio camion", c.pedaggio(), 19.0);
eq("descrivi", c.descrivi(), "Tir: 6 ruote");
double tot = 0;
for (Veicolo v : List.of(b, a, c)) tot += v.pedaggio();
eq("totale", tot, 25.0);
```

# Suggerimenti
1. `abstract class Veicolo { protected final String nome; Veicolo(String nome) { this.nome = nome; } abstract int ruote(); ... }`
2. Le sottoclassi chiamano `super(nome)` nel costruttore.
3. Nel camion: `@Override double pedaggio() { return super.pedaggio() + 10; }`

# Soluzione
```java
abstract class Veicolo {
    protected final String nome;

    Veicolo(String nome) {
        this.nome = nome;
    }

    abstract int ruote();

    double pedaggio() {
        return ruote() * 1.5;
    }

    String descrivi() {
        return nome + ": " + ruote() + " ruote";
    }
}

class Bici extends Veicolo {
    Bici(String nome) { super(nome); }
    @Override int ruote() { return 2; }
    @Override double pedaggio() { return 0; }
}

class Auto extends Veicolo {
    Auto(String nome) { super(nome); }
    @Override int ruote() { return 4; }
}

class Camion extends Veicolo {
    private final int assi;

    Camion(String nome, int assi) {
        super(nome);
        this.assi = assi;
    }

    @Override int ruote() { return assi * 2; }
    @Override double pedaggio() { return super.pedaggio() + 10; }
}
```
