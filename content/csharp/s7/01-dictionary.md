---
title: "Dizionari: Dictionary"
type: code
xp: 25
---

# Spiegazione
Un `Dictionary` associa chiavi e valori:

```csharp
var prezzi = new Dictionary<string, int>();
prezzi["spada"] = 50;           // aggiunge o sostituisce
prezzi["spada"]                 // 50
prezzi.ContainsKey("arco")      // false
prezzi.Count
```

Attenzione: leggere `prezzi["arco"]` se la chiave non c'è causa un **errore**.

# Esempio
```csharp
var capitali = new Dictionary<string, string> { ["Italia"] = "Roma" };
Console.WriteLine(capitali["Italia"]);
```

# Esercizio
Nella classe `Mappe` completa `Drago()`: crea un dizionario con `"vita"` → 100 e `"forza"` → 12, togli 30 alla vita, aggiungi `"livello"` → 5 e restituiscilo.

# Codice
```csharp
class Mappe
{
    public static Dictionary<string, int> Drago()
    {
        // scrivi qui
        return null;
    }
}
```

# Test
```csharp
var d = Mappe.Drago();
eq("vita", d["vita"], 70);
eq("forza", d["forza"], 12);
eq("livello", d["livello"], 5);
eq("quante chiavi", d.Count, 3);
```

# Suggerimenti
1. `d["vita"] = 100;`
2. `d["vita"] -= 30;`

# Soluzione
```csharp
class Mappe
{
    public static Dictionary<string, int> Drago()
    {
        var d = new Dictionary<string, int>();
        d["vita"] = 100;
        d["forza"] = 12;
        d["vita"] -= 30;
        d["livello"] = 5;
        return d;
    }
}
```
