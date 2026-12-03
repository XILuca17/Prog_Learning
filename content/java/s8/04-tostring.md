---
title: "Descrivere un oggetto: toString"
type: code
xp: 25
---

# Spiegazione
`toString()` dice come trasformare l'oggetto in testo: lo usano `println` e il `+` con le stringhe. Si scrive con `@Override` perché **ridefinisce** un metodo che tutti gli oggetti hanno.

```java
@Override
public String toString() {
    return nome + " (" + vita + " PV)";
}
```

# Esempio
```java
class Oro {
    int n;
    Oro(int n) { this.n = n; }
    @Override
    public String toString() { return n + " oro"; }
}
```

# Esercizio
Crea la classe `Mostro` con `nome` e `livello` (costruttore con entrambi) e `toString()` che restituisce ad esempio `Slime (lv 3)`.

# Codice
```java
class Mostro {
    // scrivi qui
}
```

# Test
```java
eq("toString", new Mostro("Slime", 3).toString(), "Slime (lv 3)");
eq("con +", "" + new Mostro("Topo", 1), "Topo (lv 1)");
```

# Suggerimenti
1. `public String toString()` con `@Override`.
2. Deve essere `public`.

# Soluzione
```java
class Mostro {
    String nome;
    int livello;

    Mostro(String nome, int livello) {
        this.nome = nome;
        this.livello = livello;
    }

    @Override
    public String toString() {
        return nome + " (lv " + livello + ")";
    }
}
```
