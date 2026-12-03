---
title: "LINQ: ordinare e raggruppare"
type: code
xp: 25
---

# Spiegazione
```csharp
parole.OrderBy(p => p.Length).ThenBy(p => p)     // ordina
voti.OrderByDescending(v => v)
parole.GroupBy(p => p[0])                        // gruppi con .Key
parole.Distinct()                                // senza doppioni
parole.First(p => p.StartsWith("a"))
```

# Esempio
```csharp
var g = new[] { "Ada", "Bob", "Alan" }.GroupBy(n => n[0]);
foreach (var gr in g) Console.WriteLine(gr.Key + ": " + gr.Count());
```

# Esercizio
Nella classe `Flussi` completa `Classifica(Dictionary<string, int> punti)`: i nomi per punti decrescenti (a parità, alfabetico) e `ContaIniziali(List<string> nomi)` → `Dictionary<char, int>` con `GroupBy` e `ToDictionary`.

# Codice
```csharp
class Flussi
{
    public static List<string> Classifica(Dictionary<string, int> punti)
    {
        // scrivi qui
        return null;
    }

    public static Dictionary<char, int> ContaIniziali(List<string> nomi)
    {
        // scrivi qui
        return null;
    }
}
```

# Test
```csharp
eq("classifica", Flussi.Classifica(new Dictionary<string, int> { ["Bob"] = 5, ["Zoe"] = 9, ["Ada"] = 9 }), new[] { "Ada", "Zoe", "Bob" });
var c = Flussi.ContaIniziali(new List<string> { "Ada", "Bob", "Alan" });
eq("A", c['A'], 2);
eq("B", c['B'], 1);
```

# Suggerimenti
1. `.OrderByDescending(kv => kv.Value).ThenBy(kv => kv.Key)`
2. `.GroupBy(n => n[0]).ToDictionary(g => g.Key, g => g.Count())`

# Soluzione
```csharp
class Flussi
{
    public static List<string> Classifica(Dictionary<string, int> punti)
    {
        return punti.OrderByDescending(kv => kv.Value).ThenBy(kv => kv.Key, StringComparer.Ordinal).Select(kv => kv.Key).ToList();
    }

    public static Dictionary<char, int> ContaIniziali(List<string> nomi)
    {
        return nomi.GroupBy(n => n[0]).ToDictionary(g => g.Key, g => g.Count());
    }
}
```
