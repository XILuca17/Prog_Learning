---
title: "Scorrere un dizionario"
type: code
xp: 25
---

# Spiegazione
Un `Dictionary` non ha un ordine garantito. Un `SortedDictionary` tiene le chiavi **ordinate**. Si scorre con `foreach` sulle coppie:

```csharp
var voti = new SortedDictionary<string, int> { ["Zoe"] = 7, ["Ada"] = 9 };
foreach (var (nome, voto) in voti)
    Console.WriteLine($"{nome}: {voto}");   // Ada prima di Zoe
```

# Esempio
```csharp
var m = new SortedDictionary<string, int> { ["b"] = 2, ["a"] = 1 };
foreach (var kv in m) Console.WriteLine(kv.Key + "=" + kv.Value);
```

# Esercizio
Nella classe `Mappe` completa `Promossi(Dictionary<string, int> voti)`: la lista dei nomi con voto almeno 6, in ordine alfabetico.

# Codice
```csharp
class Mappe
{
    public static List<string> Promossi(Dictionary<string, int> voti)
    {
        // scrivi qui
        return null;
    }
}
```

# Test
```csharp
eq("promossi", Mappe.Promossi(new Dictionary<string, int> { ["Zoe"] = 7, ["Bob"] = 5, ["Ada"] = 6, ["Cid"] = 10 }), new[] { "Ada", "Cid", "Zoe" });
```

# Suggerimenti
1. `new SortedDictionary<string, int>(voti)` ordina le chiavi.
2. `foreach (var (nome, voto) in ...)`

# Soluzione
```csharp
class Mappe
{
    public static List<string> Promossi(Dictionary<string, int> voti)
    {
        var r = new List<string>();
        foreach (var (nome, voto) in new SortedDictionary<string, int>(voti, StringComparer.Ordinal))
        {
            if (voto >= 6) r.Add(nome);
        }
        return r;
    }
}
```
