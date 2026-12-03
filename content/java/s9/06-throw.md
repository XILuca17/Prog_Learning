---
title: "Lanciare le tue eccezioni"
type: code
xp: 25
---

# Spiegazione
Con `throw` si lancia un'eccezione. Le tue eccezioni sono classi che estendono `RuntimeException` (o `Exception`):

```java
class ManaFinito extends RuntimeException {
    ManaFinito(String msg) { super(msg); }
}

if (costo > mana) throw new ManaFinito("mana insufficiente");
```

# Esempio
```java
try {
    throw new IllegalArgumentException("età negativa");
} catch (IllegalArgumentException e) {
    System.out.println(e.getMessage());
}
```

# Esercizio
Crea l'eccezione `SaldoInsufficiente` (estende `RuntimeException`, con un costruttore che riceve il messaggio) e la classe `Banca` con `static int preleva(int saldo, int importo)`: il nuovo saldo, oppure lancia `SaldoInsufficiente("saldo insufficiente")`.

# Codice
```java
// scrivi qui l'eccezione e la classe Banca
```

# Test
```java
eq("prelievo", Banca.preleva(100, 30), 70);
String msg = null;
try {
    Banca.preleva(10, 50);
} catch (SaldoInsufficiente e) {
    msg = e.getMessage();
}
eq("errore", msg, "saldo insufficiente");
```

# Suggerimenti
1. `class SaldoInsufficiente extends RuntimeException { ... super(msg); ... }`
2. `throw new SaldoInsufficiente("saldo insufficiente");`

# Soluzione
```java
class SaldoInsufficiente extends RuntimeException {
    SaldoInsufficiente(String msg) {
        super(msg);
    }
}

class Banca {
    static int preleva(int saldo, int importo) {
        if (importo > saldo) throw new SaldoInsufficiente("saldo insufficiente");
        return saldo - importo;
    }
}
```
