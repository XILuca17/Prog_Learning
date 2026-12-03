---
title: "Lambda"
type: code
xp: 25
---

# Spiegazione
Una **lambda** è una funzione scritta al volo: `x => x * 2`. Si salva in un `Func<...>` (l'ultimo tipo è il risultato) o si passa ad altri metodi:

```csharp
Func<int, int> doppio = x => x * 2;
doppio(5);    // 10
Func<string, bool> lunga = s => s.Length > 5;
parole.Sort((a, b) => a.Length - b.Length);
```

# Esempio
```csharp
Func<int, int> quadrato = x => x * x;
Console.WriteLine(quadrato(9));
```

# Esercizio
Nella classe `Lambda` completa `PerLunghezza(List<string> v)` (una copia ordinata per lunghezza e, a parità, alfabetica, con `Sort` e una lambda) e `Moltiplicatore(int k)` che restituisce un `Func<int, int>`.

# Codice
```csharp
class Lambda
{
    public static List<string> PerLunghezza(List<string> v)
    {
        // scrivi qui
        return v;
    }

    public static Func<int, int> Moltiplicatore(int k)
    {
        // scrivi qui
        return null;
    }
}
```

# Test
```csharp
eq("ordinate", Lambda.PerLunghezza(new List<string> { "orco", "re", "elfo", "su" }), new[] { "re", "su", "elfo", "orco" });
eq("triplo", Lambda.Moltiplicatore(3)(5), 15);
```

# Suggerimenti
1. Copia la lista prima di ordinarla.
2. `return x => x * k;`

# Soluzione
```csharp
class Lambda
{
    public static List<string> PerLunghezza(List<string> v)
    {
        var r = new List<string>(v);
        r.Sort((a, b) => a.Length != b.Length ? a.Length - b.Length : string.CompareOrdinal(a, b));
        return r;
    }

    public static Func<int, int> Moltiplicatore(int k)
    {
        return x => x * k;
    }
}
```
