---
title: "Liste che crescono: List"
type: code
xp: 25
---

# Spiegazione
Una `List<T>` cresce e si accorcia:

```csharp
var zaino = new List<string>();
zaino.Add("spada");
zaino.Add("mappa");
zaino[0]                   // "spada"
zaino.Count                // 2 (nelle liste si chiama Count!)
zaino.Remove("mappa");
zaino.Contains("spada")    // true
```

# Esempio
```csharp
var n = new List<int> { 1, 2 };
n.Add(3);
Console.WriteLine(string.Join(" ", n));
```

# Esercizio
Nella classe `Liste` completa `Pari(List<int> numeri)`: una nuova lista con i soli pari.

# Codice
```csharp
class Liste
{
    public static List<int> Pari(List<int> numeri)
    {
        // scrivi qui
        return null;
    }
}
```

# Test
```csharp
eq("pari", Liste.Pari(new List<int> { 1, 2, 3, 4, 6 }), new[] { 2, 4, 6 });
eq("nessuno", Liste.Pari(new List<int> { 1, 3 }), new int[0]);
```

# Suggerimenti
1. `var r = new List<int>();`
2. `r.Add(n)` se è pari.

# Soluzione
```csharp
class Liste
{
    public static List<int> Pari(List<int> numeri)
    {
        var r = new List<int>();
        foreach (int n in numeri)
        {
            if (n % 2 == 0) r.Add(n);
        }
        return r;
    }
}
```
