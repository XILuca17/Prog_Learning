---
title: "Incapsulamento: private e getter"
type: code
xp: 25
---

# Spiegazione
I campi `private` non si toccano da fuori: si leggono con un **getter** e si cambiano con metodi che controllano i valori.

```java
class Conto {
    private int saldo;
    int getSaldo() { return saldo; }
    boolean preleva(int x) {
        if (x > saldo) return false;
        saldo -= x;
        return true;
    }
}
```

# Esempio
```java
class Moneta {
    private final int valore;
    Moneta(int v) { valore = v; }
    int getValore() { return valore; }
}
```

# Esercizio
Crea la classe `Eroe` con `nome` e `vita` privati, costruttore `Eroe(String nome)` (vita 100), `getVita()`, `colpito(int danno)` (minimo 0) e `cura(int n)` (massimo 100).

# Codice
```java
class Eroe {
    // scrivi qui
}
```

# Test
```java
Eroe e = new Eroe("Ada");
e.colpito(30);
eq("colpo", e.getVita(), 70);
e.cura(50);
eq("massimo 100", e.getVita(), 100);
e.colpito(500);
eq("minimo 0", e.getVita(), 0);
```

# Suggerimenti
1. `Math.max` e `Math.min` tengono i limiti.
2. I campi sono `private`.

# Soluzione
```java
class Eroe {
    private String nome;
    private int vita;

    Eroe(String nome) {
        this.nome = nome;
        this.vita = 100;
    }

    int getVita() {
        return vita;
    }

    void colpito(int danno) {
        vita = Math.max(vita - danno, 0);
    }

    void cura(int n) {
        vita = Math.min(vita + n, 100);
    }
}
```
