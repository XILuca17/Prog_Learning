---
title: static, overloading e riferimenti
type: predict
xp: 30
---

# Spiegazione
- Un campo **`static`** appartiene alla **classe**, non al singolo oggetto: è condiviso da tutte le istanze.
- Un metodo **`static`** si chiama con il nome della classe (`Math.max(...)`) e non può usare `this`.
- **Overloading**: più metodi con lo stesso nome ma parametri diversi; Java sceglie in base ai tipi degli argomenti.
- Le variabili di tipo oggetto contengono un **riferimento**: assegnare `b = a` non copia l'oggetto, crea un secondo nome per lo stesso oggetto. I tipi primitivi (`int`, `double`...) invece si copiano.
- Java passa sempre i parametri **per valore**: per gli oggetti viene copiato il riferimento, quindi il metodo può modificare l'oggetto ma non sostituirlo per chi l'ha chiamato.

# Esempio
```java
class Contatore {
    static int totale = 0;
    int mio = 0;
    void incrementa() { mio++; totale++; }
}
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```java
public class Main {
    static int creati = 0;
    int valore;

    Main(int v) {
        valore = v;
        creati++;
    }

    static String descrivi(int x) { return "int " + x; }
    static String descrivi(double x) { return "double " + x; }
    static String descrivi(String x) { return "testo " + x; }

    static void cambia(Main m, int n) {
        m.valore = 99;
        n = 99;
        m = new Main(5);
        m.valore = 7;
    }

    public static void main(String[] args) {
        Main a = new Main(1);
        Main b = a;
        b.valore = 2;
        System.out.println(a.valore);
        int n = 3;
        cambia(a, n);
        System.out.println(a.valore + " " + n);
        System.out.println(creati);
        System.out.println(descrivi(4));
        System.out.println(descrivi(4.0));
        System.out.println(descrivi("4"));
        System.out.println(a == b);
    }
}
```

# Suggerimenti
1. `b` e `a` sono lo stesso oggetto: modificare `b.valore` cambia anche `a.valore`.
2. `cambia` modifica l'oggetto ricevuto (99), ma riassegnare `m` e `n` dentro il metodo non ha effetto fuori. Però crea un nuovo `Main`!
3. Gli oggetti creati in tutto sono 2.

# Soluzione
```
2
99 3
2
int 4
double 4.0
testo 4
true
```
