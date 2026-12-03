---
title: "Chiavi che mancano"
type: code
xp: 25
---

# Spiegazione
Per leggere senza rischiare errori:

```csharp
if (prezzi.TryGetValue("arco", out int p)) { ... }   // false se manca
prezzi.GetValueOrDefault("arco", 0)                  // 0 se manca
```

# Esempio
```csharp
var p = new Dictionary<string, int> { ["mela"] = 1 };
Console.WriteLine(p.GetValueOrDefault("pera", -1));
```

# Esercizio
Nella classe `Mappe` completa `Prezzo(Dictionary<string, int> listino, string oggetto)`: il prezzo oppure -1.

# Codice
```csharp
class Mappe
{
    public static int Prezzo(Dictionary<string, int> listino, string oggetto)
    {
        // scrivi qui
        return listino[oggetto];
    }
}
```

# Test
```csharp
var l = new Dictionary<string, int> { ["spada"] = 50, ["sasso"] = 0 };
eq("presente", Mappe.Prezzo(l, "spada"), 50);
eq("gratis", Mappe.Prezzo(l, "sasso"), 0);
eq("assente", Mappe.Prezzo(l, "arco"), -1);
```

# Suggerimenti
1. `listino.TryGetValue(oggetto, out int p)`
2. Oppure `GetValueOrDefault(oggetto, -1)`.

# Soluzione
```csharp
class Mappe
{
    public static int Prezzo(Dictionary<string, int> listino, string oggetto)
    {
        return listino.TryGetValue(oggetto, out int p) ? p : -1;
    }
}
```
