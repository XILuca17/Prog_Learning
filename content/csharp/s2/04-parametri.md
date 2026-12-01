---
title: ref, out, params e argomenti con nome
type: predict
xp: 35
---

# Spiegazione
C# offre tanti modi di passare argomenti:

```csharp
void Aumenta(ref int x) { x++; }          // passa la variabile stessa (deve essere inizializzata)
bool Dividi(int a, int b, out int q) {    // out: il metodo DEVE assegnarla
    q = b == 0 ? 0 : a / b;
    return b != 0;
}
int Somma(params int[] numeri) { ... }    // numero variabile di argomenti: Somma(1, 2, 3)
string Saluta(string nome, string saluto = "Ciao") => $"{saluto} {nome}";   // parametro opzionale
Saluta(saluto: "Ehi", nome: "Ada");      // argomenti con nome, in qualsiasi ordine
```

E soprattutto: **class** e **struct** si comportano diversamente!

- `class` è un tipo **riferimento**: assegnare copia il riferimento, entrambe le variabili vedono lo stesso oggetto
- `struct` è un tipo **valore**: assegnare copia tutti i campi

Le **tuple** permettono di restituire più valori: `(int min, int max) MinMax(...)`.

# Esempio
```csharp
var (q, r) = (17 / 5, 17 % 5);
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```csharp
using System;

struct PuntoS { public int X; }
class PuntoC { public int X; }

class Program {
    static void Raddoppia(int x) { x *= 2; }
    static void Raddoppia(ref int x) { x *= 2; }
    static int Somma(params int[] v) { int s = 0; foreach (var n in v) s += n; return s; }
    static string Tag(string testo, string apri = "<", string chiudi = ">") => apri + testo + chiudi;
    static (int min, int max) Estremi(int[] v) {
        int mn = v[0], mx = v[0];
        foreach (var n in v) { mn = Math.Min(mn, n); mx = Math.Max(mx, n); }
        return (mn, mx);
    }

    static void Main() {
        int a = 5;
        Raddoppia(a);
        Console.WriteLine(a);
        Raddoppia(ref a);
        Console.WriteLine(a);
        Console.WriteLine(Somma() + Somma(1, 2, 3));
        Console.WriteLine(Tag("b") + Tag("i", chiudi: "]"));
        var s1 = new PuntoS { X = 1 };
        var s2 = s1;
        s2.X = 9;
        var c1 = new PuntoC { X = 1 };
        var c2 = c1;
        c2.X = 9;
        Console.WriteLine($"{s1.X} {c1.X}");
        var (min, max) = Estremi(new[] { 4, -2, 7 });
        Console.WriteLine($"{min}..{max}");
        Console.WriteLine(int.TryParse("12x", out int n) ? n : -1);
    }
}
```

# Suggerimenti
1. Senza `ref` il metodo raddoppia una copia; con `ref` raddoppia `a`.
2. `Somma()` senza argomenti vale 0. Nel secondo `Tag` cambia solo il carattere di chiusura.
3. Lo struct si copia, la classe no. `"12x"` non è un intero valido.

# Soluzione
```
5
10
6
<b><i]
1 9
-2..7
-1
```
