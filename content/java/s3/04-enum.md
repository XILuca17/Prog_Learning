---
title: enum con superpoteri
type: predict
xp: 35
---

# Spiegazione
In Java un `enum` è una vera classe: può avere campi, costruttore e metodi.

```java
enum Pianeta {
    MERCURIO(3.7), TERRA(9.8), GIOVE(24.8);    // le costanti chiamano il costruttore

    private final double gravita;
    Pianeta(double g) { gravita = g; }
    double peso(double massa) { return massa * gravita; }
}

Pianeta.TERRA.peso(10);        // 98.0
Pianeta.valueOf("GIOVE");      // dal testo alla costante
Pianeta.values();              // tutte le costanti, in ordine
Pianeta.TERRA.ordinal();       // 1 (posizione)
Pianeta.TERRA.name();          // "TERRA"
```

Gli enum funzionano benissimo con lo `switch` (anche nella forma moderna con `->` che restituisce un valore) e con `EnumMap`/`EnumSet`.

# Esempio
```java
String clima = switch (stagione) {
    case INVERNO -> "freddo";
    case ESTATE -> "caldo";
    default -> "mite";
};
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```java
public class Main {
    enum Rarita {
        COMUNE(1), RARA(5), EPICA(20), LEGGENDARIA(100);

        private final int moltiplicatore;

        Rarita(int m) {
            moltiplicatore = m;
        }

        int valore(int base) {
            return base * moltiplicatore;
        }

        Rarita successiva() {
            Rarita[] tutte = values();
            return tutte[Math.min(ordinal() + 1, tutte.length - 1)];
        }
    }

    public static void main(String[] args) {
        Rarita r = Rarita.RARA;
        System.out.println(r + " " + r.ordinal());
        System.out.println(r.valore(3));
        System.out.println(r.successiva().successiva());
        System.out.println(Rarita.LEGGENDARIA.successiva().name().length());
        String colore = switch (Rarita.valueOf("EPICA")) {
            case COMUNE -> "grigio";
            case RARA -> "blu";
            case EPICA -> "viola";
            case LEGGENDARIA -> "oro";
        };
        System.out.println(colore);
        int tot = 0;
        for (Rarita x : Rarita.values()) tot += x.valore(1);
        System.out.println(tot);
    }
}
```

# Suggerimenti
1. Stampare un enum mostra il suo nome; `ordinal()` parte da 0.
2. La successiva di RARA è EPICA, poi LEGGENDARIA; la successiva di LEGGENDARIA è sé stessa.
3. La somma dei moltiplicatori è 1 + 5 + 20 + 100.

# Soluzione
```
RARA 1
15
LEGGENDARIA
11
viola
126
```
