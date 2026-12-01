---
title: record, enum e pattern matching
type: predict
xp: 40
---

# Spiegazione
Il C# moderno ha strumenti potentissimi per modellare i dati:

```csharp
record Punto(int X, int Y);                    // immutabile, Equals e ToString automatici
var p = new Punto(1, 2);
var q = p with { Y = 5 };                      // copia modificata: Punto { X = 1, Y = 5 }

enum Stato { Attivo, Pausa, Finito }
[Flags] enum Permessi { Nessuno = 0, Leggi = 1, Scrivi = 2, Tutti = Leggi | Scrivi }
```

La **switch expression** con i **pattern** sostituisce lunghe catene di `if`:

```csharp
string Descrivi(object o) => o switch {
    null => "niente",
    int n when n < 0 => "negativo",
    int n => $"intero {n}",
    string { Length: 0 } => "stringa vuota",     // property pattern
    Punto(0, 0) => "origine",                    // positional pattern
    Punto { X: > 0 } => "a destra",              // relational pattern
    _ => "altro"                                 // scarto: tutti gli altri casi
};
```

# Esempio
```csharp
var (x, y) = new Punto(3, 4);   // decostruzione di un record
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```csharp
using System;

record Carta(string Seme, int Valore);

enum Fase { Pesca, Gioca, Scarta }

class Program {
    static string Nome(Carta c) => c switch {
        { Valore: 1 } => $"Asso di {c.Seme}",
        { Valore: > 10 } => $"Figura di {c.Seme}",
        (_, var v) when v % 2 == 0 => $"{v} pari",
        _ => $"{c.Valore} dispari"
    };

    static void Main() {
        var a = new Carta("cuori", 1);
        var b = a with { Valore = 12 };
        Console.WriteLine(Nome(a));
        Console.WriteLine(Nome(b));
        Console.WriteLine(Nome(new Carta("picche", 8)));
        Console.WriteLine(Nome(new Carta("fiori", 7)));
        Console.WriteLine(b);
        Console.WriteLine(a == new Carta("cuori", 1));
        var f = Fase.Gioca;
        Console.WriteLine($"{f} {(int)f} {f + 1}");
        object[] cose = { 3, "ciao", 2.5, null };
        foreach (var o in cose) {
            Console.Write(o switch {
                int i => "i" + i,
                string s => "s" + s.Length,
                null => "n",
                _ => "?"
            });
        }
        Console.WriteLine();
    }
}
```

# Suggerimenti
1. `b` è una copia di `a` con valore 12: è una figura.
2. Un record si stampa come `Carta { Seme = cuori, Valore = 12 }` e due record con gli stessi valori sono uguali.
3. `Fase.Gioca` vale 1; `f + 1` è `Scarta`. Il double 2.5 finisce nel caso `_`.

# Soluzione
```
Asso di cuori
Figura di cuori
8 pari
7 dispari
Carta { Seme = cuori, Valore = 12 }
True
Gioca 1 Scarta
i3s4?n
```
