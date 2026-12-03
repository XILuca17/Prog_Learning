---
title: "Boss: l'arena degli oggetti"
type: boss
xp: 120
---

# Spiegazione
Nell'arena combattono oggetti.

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
class Combattente {
    // scrivi qui
}
```

# Fase 1
Crea la classe `Combattente` con `nome`, `vita`, `forza` privati, costruttore, getter `getNome()` e `getVita()`, e i metodi `vivo()` e `subisci(int d)` (vita minima 0).

# Test 1
```java
Combattente c = new Combattente("A", 30, 10);
c.subisci(12);
eq("vita", c.getVita(), 18);
c.subisci(100);
eq("minimo 0", c.getVita(), 0);
eq("sconfitto", c.vivo(), false);
```

# Suggerimenti 1
1. Campi `private`, metodi senza `static`.
2. `vita = Math.max(vita - d, 0);`

# Fase 2
Aggiungi `colpisci(Combattente altro)` e `toString()` → `"A: 30 PV"`.

# Test 2
```java
Combattente a = new Combattente("A", 30, 10);
Combattente b = new Combattente("B", 15, 4);
a.colpisci(b);
eq("colpo", b.getVita(), 5);
eq("toString", a.toString(), "A: 30 PV");
```

# Suggerimenti 2
1. `altro.subisci(forza);`
2. Ricorda `@Override` e `public`.

# Fase 3
Crea la classe `Arena` con `static String duello(Combattente a, Combattente b)`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore.

# Test 3
```java
eq("duello", Arena.duello(new Combattente("Ada", 20, 8), new Combattente("Bob", 30, 5)), "Ada");
```

# Suggerimenti 3
1. `while (a.vivo() && b.vivo())`
2. b risponde solo se è vivo.

# Suggerimenti
1. Campi `private`, metodi senza `static`.
2. `vita = Math.max(vita - d, 0);`

# Soluzione
```java
class Combattente {
    private String nome;
    private int vita, forza;

    Combattente(String nome, int vita, int forza) {
        this.nome = nome;
        this.vita = vita;
        this.forza = forza;
    }

    String getNome() { return nome; }
    int getVita() { return vita; }
    boolean vivo() { return vita > 0; }

    void subisci(int d) {
        vita = Math.max(vita - d, 0);
    }

    void colpisci(Combattente altro) {
        altro.subisci(forza);
    }

    @Override
    public String toString() {
        return nome + ": " + vita + " PV";
    }
}

class Arena {
    static String duello(Combattente a, Combattente b) {
        while (a.vivo() && b.vivo()) {
            a.colpisci(b);
            if (b.vivo()) b.colpisci(a);
        }
        return a.vivo() ? a.getNome() : b.getNome();
    }
}
```
