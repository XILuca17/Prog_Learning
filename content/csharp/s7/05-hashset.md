---
title: "Insiemi: HashSet"
type: code
xp: 25
---

# Spiegazione
Un `HashSet` non ha doppioni:

```csharp
var visti = new HashSet<string>();
visti.Add("a");      // true
visti.Add("a");      // false: c'era già
visti.Contains("a")  // true
```

# Esempio
```csharp
var l = new HashSet<char>("mamma");
Console.WriteLine(l.Count);
```

# Esercizio
Nella classe `Mappe` completa `PrimoRipetuto(List<string> v)`: il primo elemento che compare per la seconda volta, oppure `null`.

# Codice
```csharp
class Mappe
{
    public static string PrimoRipetuto(List<string> v)
    {
        // scrivi qui
        return "";
    }
}
```

# Test
```csharp
eq("ripetuto", Mappe.PrimoRipetuto(new List<string> { "a", "b", "c", "b", "a" }), "b");
eq("nessuno", Mappe.PrimoRipetuto(new List<string> { "x", "y" }), null);
```

# Suggerimenti
1. `visti.Add(x)` restituisce `false` se c'era già!
2. Altrimenti `return null;`

# Soluzione
```csharp
class Mappe
{
    public static string PrimoRipetuto(List<string> v)
    {
        var visti = new HashSet<string>();
        foreach (string x in v)
        {
            if (!visti.Add(x)) return x;
        }
        return null;
    }
}
```
