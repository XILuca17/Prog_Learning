---
title: "Variabili e tipi"
type: code
xp: 25
---

# Spiegazione
Ogni variabile ha un **tipo** dichiarato: `int` (interi), `double` (con la virgola), `boolean`, `char`, `String`. Con `var` Java lo deduce da solo.

```java
int vite = 3;
double prezzo = 2.5;
String nome = "Ada";
var oro = 50;        // int
vite -= 1;
```

# Esempio
```java
int oro = 50;
oro += 10;
System.out.println("Oro: " + oro);
```

# Esercizio
Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.

# Codice
```java
public class Main {
    public static void main(String[] args) {
        // scrivi qui
    }
}
```

# Test
```java
check("output", OUTPUT.equals("Monete: 70\n"), "atteso:\nMonete: 70\n");
```

# Suggerimenti
1. `int monete = 20;` poi `monete += 15;` e `monete *= 2;`
2. `System.out.println("Monete: " + monete);`

# Soluzione
```java
public class Main {
    public static void main(String[] args) {
        int monete = 20;
        monete += 15;
        monete *= 2;
        System.out.println("Monete: " + monete);
    }
}
```
