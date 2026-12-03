---
title: "Ordinare liste"
type: code
xp: 25
---

# Spiegazione
```csharp
lista.Sort();                        // crescente
lista.Sort((a, b) => b.CompareTo(a)); // decrescente
lista.Reverse();
var copia = new List<int>(lista);    // una copia
```

# Esempio
```csharp
var v = new List<int> { 5, 20, 3 };
v.Sort();
Console.WriteLine(string.Join(" ", v));
```

# Esercizio
Nella classe `Liste` completa `OrdinateUniche(List<string> parole)`: una nuova lista senza doppioni, in ordine alfabetico (usa `string.CompareOrdinal` nel `Sort`).

# Codice
```csharp
class Liste
{
    public static List<string> OrdinateUniche(List<string> parole)
    {
        // scrivi qui
        return parole;
    }
}
```

# Test
```csharp
eq("uniche", Liste.OrdinateUniche(new List<string> { "mappa", "corda", "mappa", "arco" }), new[] { "arco", "corda", "mappa" });
```

# Suggerimenti
1. Aggiungi solo se `!r.Contains(p)`.
2. Poi `r.Sort(string.CompareOrdinal)`.

# Soluzione
```csharp
class Liste
{
    public static List<string> OrdinateUniche(List<string> parole)
    {
        var r = new List<string>();
        foreach (string p in parole)
        {
            if (!r.Contains(p)) r.Add(p);
        }
        r.Sort(string.CompareOrdinal);
        return r;
    }
}
```
