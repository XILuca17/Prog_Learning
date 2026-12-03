---
title: "Scorrere: foreach"
type: code
xp: 25
---

# Spiegazione
Il ciclo **foreach** scorre tutti gli elementi senza indici:

```csharp
int somma = 0;
foreach (int v in voti) somma += v;
```

# Esempio
```csharp
string[] zaino = { "spada", "mappa" };
foreach (string o in zaino) Console.WriteLine(o);
```

# Esercizio
Nella classe `Arr` completa `Media(int[] v)` (0 se vuoto).

# Codice
```csharp
class Arr
{
    public static double Media(int[] v)
    {
        // scrivi qui
        return -1;
    }
}
```

# Test
```csharp
eq("4 voti", Arr.Media(new[] { 6, 7, 8, 10 }), 7.75);
eq("vuoto", Arr.Media(new int[0]), 0.0);
```

# Suggerimenti
1. `foreach (int x in v) s += x;`
2. Il cast `(double)` per la virgola.

# Soluzione
```csharp
class Arr
{
    public static double Media(int[] v)
    {
        if (v.Length == 0) return 0;
        int s = 0;
        foreach (int x in v) s += x;
        return (double)s / v.Length;
    }
}
```
