---
title: "LINQ: filtrare e trasformare"
type: code
xp: 25
---

# Spiegazione
**LINQ** elabora le collezioni come in una catena di montaggio:

```csharp
List<int> quadratiPari = numeri
    .Where(n => n % 2 == 0)     // tiene i pari
    .Select(n => n * n)         // li trasforma
    .ToList();                  // raccoglie

int somma = numeri.Sum();
int quanti = parole.Count(p => p.Length > 3);
```

# Esempio
```csharp
var v = new List<int> { 1, 2, 3, 4 };
Console.WriteLine(string.Join(" ", v.Where(x => x > 2)));
```

# Esercizio
Nella classe `Flussi` completa `LunghezzeLunghe(List<string> parole)` (le lunghezze delle parole con più di 3 lettere) e `SommaQuadrati(List<int> v)`, usando LINQ.

# Codice
```csharp
class Flussi
{
    public static List<int> LunghezzeLunghe(List<string> parole)
    {
        // scrivi qui
        return null;
    }

    public static int SommaQuadrati(List<int> v)
    {
        // scrivi qui
        return -1;
    }
}
```

# Test
```csharp
eq("lunghe", Flussi.LunghezzeLunghe(new List<string> { "re", "drago", "elfo", "su" }), new[] { 5, 4 });
eq("quadrati", Flussi.SommaQuadrati(new List<int> { 1, 2, 3 }), 14);
eq("vuota", Flussi.SommaQuadrati(new List<int>()), 0);
```

# Suggerimenti
1. `.Where(...)` poi `.Select(p => p.Length)` poi `.ToList()`.
2. `v.Sum(x => x * x)`

# Soluzione
```csharp
class Flussi
{
    public static List<int> LunghezzeLunghe(List<string> parole)
    {
        return parole.Where(p => p.Length > 3).Select(p => p.Length).ToList();
    }

    public static int SommaQuadrati(List<int> v)
    {
        return v.Sum(x => x * x);
    }
}
```
