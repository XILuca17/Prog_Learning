---
title: "Contare con un dizionario"
type: code
xp: 25
---

# Spiegazione
Per contare: se la chiave c'è aumenti, altrimenti parti da 1. In una riga:

```csharp
var c = new Dictionary<string, int>();
foreach (string p in parole)
    c[p] = c.GetValueOrDefault(p) + 1;
```

# Esempio
```csharp
var c = new Dictionary<char, int>();
foreach (char l in "mamma") c[l] = c.GetValueOrDefault(l) + 1;
Console.WriteLine(c['m']);
```

# Esercizio
Nella classe `Mappe` completa `ContaParole(string frase)`: parola (minuscola) → quante volte compare.

# Codice
```csharp
class Mappe
{
    public static Dictionary<string, int> ContaParole(string frase)
    {
        // scrivi qui
        return null;
    }
}
```

# Test
```csharp
var c = Mappe.ContaParole("Il gatto e il topo");
eq("il", c["il"], 2);
eq("gatto", c["gatto"], 1);
eq("parole diverse", c.Count, 4);
```

# Suggerimenti
1. Spezza con `Split`.
2. `c[p] = c.GetValueOrDefault(p) + 1;`

# Soluzione
```csharp
class Mappe
{
    public static Dictionary<string, int> ContaParole(string frase)
    {
        var c = new Dictionary<string, int>();
        foreach (string p in frase.ToLower().Split(' ', StringSplitOptions.RemoveEmptyEntries))
        {
            c[p] = c.GetValueOrDefault(p) + 1;
        }
        return c;
    }
}
```
