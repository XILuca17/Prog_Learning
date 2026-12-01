---
title: Eccezioni
type: code
xp: 35
---

# Spiegazione
Quando qualcosa va storto, Java **lancia un'eccezione** che risale le chiamate finché qualcuno non la cattura:

```java
try {
    int n = Integer.parseInt("abc");        // lancia NumberFormatException
} catch (NumberFormatException e) {
    System.out.println("Non è un numero: " + e.getMessage());
} finally {
    System.out.println("eseguito sempre");
}
```

Puoi lanciare eccezioni e crearne di tue:

```java
class SaldoInsufficiente extends Exception {
    SaldoInsufficiente(String msg) { super(msg); }
}

void preleva(int x) throws SaldoInsufficiente {   // "checked": va dichiarata
    if (x > saldo) throw new SaldoInsufficiente("mancano " + (x - saldo));
    saldo -= x;
}
```

- **checked** (estendono `Exception`): il compilatore obbliga a gestirle o dichiararle con `throws`
- **unchecked** (estendono `RuntimeException`, come `IllegalArgumentException`, `NullPointerException`): errori di programmazione, non vanno dichiarate

# Esempio
```java
if (eta < 0) throw new IllegalArgumentException("età negativa");
```

# Esercizio
Crea l'eccezione checked `PozioneFinita` e la classe `Borsa` con:

- costruttore `Borsa(int pozioni)` che lancia `IllegalArgumentException` se il numero è negativo
- `void bevi() throws PozioneFinita` → toglie una pozione, o lancia `PozioneFinita` con messaggio `"borsa vuota"`
- `static int leggiQuantita(String s)` → converte il testo in numero; se non è valido restituisce 0 (cattura `NumberFormatException`)

# Codice
```java
// scrivi qui
```

# Test
```java
Borsa b = new Borsa(1);
String esito = "";
try {
    b.bevi();
    b.bevi();
    esito = "nessun errore";
} catch (PozioneFinita e) {
    esito = e.getMessage();
}
eq("pozione finita", esito, "borsa vuota");
check("è checked", Exception.class.isAssignableFrom(PozioneFinita.class) && !RuntimeException.class.isAssignableFrom(PozioneFinita.class), "PozioneFinita deve estendere Exception");
boolean lanciata = false;
try {
    new Borsa(-1);
} catch (IllegalArgumentException e) {
    lanciata = true;
}
eq("negativa", lanciata, true);
eq("quantità", Borsa.leggiQuantita("12"), 12);
eq("quantità errata", Borsa.leggiQuantita("tante"), 0);
```

# Suggerimenti
1. `class PozioneFinita extends Exception { PozioneFinita(String m) { super(m); } }`
2. Nel costruttore: `if (pozioni < 0) throw new IllegalArgumentException("negativo");`
3. In `leggiQuantita` usa `try { return Integer.parseInt(s); } catch (NumberFormatException e) { return 0; }`

# Soluzione
```java
class PozioneFinita extends Exception {
    PozioneFinita(String msg) {
        super(msg);
    }
}

class Borsa {
    private int pozioni;

    Borsa(int pozioni) {
        if (pozioni < 0) throw new IllegalArgumentException("numero negativo");
        this.pozioni = pozioni;
    }

    void bevi() throws PozioneFinita {
        if (pozioni == 0) throw new PozioneFinita("borsa vuota");
        pozioni--;
    }

    static int leggiQuantita(String s) {
        try {
            return Integer.parseInt(s);
        } catch (NumberFormatException e) {
            return 0;
        }
    }
}
```
