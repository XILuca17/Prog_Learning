---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti.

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
class Negozio {
    // scrivi qui i metodi static
}
```

# Fase 1
Nella classe `Negozio` scrivi `static int totale(int prezzo, int quantita)`.

# Test 1
```java
eq("totale", Negozio.totale(12, 5), 60);
```

# Suggerimenti 1
1. `return prezzo * quantita;`
2. Il metodo è `static`.

# Fase 2
Aggiungi `static double scontato(int prezzo, int sconto)` (sconto in percentuale).

# Test 2
```java
eq("20%", Negozio.scontato(50, 20), 40.0);
eq("15%", Negozio.scontato(10, 15), 8.5);
```

# Suggerimenti 2
1. `prezzo * (100 - sconto) / 100.0`
2. `100.0` dà la virgola.

# Fase 3
Aggiungi `static String scontrino(int quantita, int prezzo)` → `"5 pozioni x 12 = 60"`.

# Test 3
```java
eq("scontrino", Negozio.scontrino(5, 12), "5 pozioni x 12 = 60");
```

# Suggerimenti 3
1. Unisci con `+` oppure `String.format`.
2. Riusa `totale`.

# Suggerimenti
1. `return prezzo * quantita;`
2. Il metodo è `static`.

# Soluzione
```java
class Negozio {
    static int totale(int prezzo, int quantita) {
        return prezzo * quantita;
    }

    static double scontato(int prezzo, int sconto) {
        return prezzo * (100 - sconto) / 100.0;
    }

    static String scontrino(int quantita, int prezzo) {
        return quantita + " pozioni x " + prezzo + " = " + totale(prezzo, quantita);
    }
}
```
