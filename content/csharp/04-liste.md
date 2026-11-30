---
title: Liste e LINQ
type: fill
xp: 25
---

# Spiegazione
`List<T>` è una lista che cresce:

```csharp
var nomi = new List<string> { "Ada", "Bob" };
nomi.Add("Cid");
Console.WriteLine(nomi.Count);   // 3
```

**LINQ** permette di interrogare le liste in modo molto espressivo:

- `.Where(x => condizione)` filtra
- `.Select(x => trasformazione)` trasforma
- `.Sum()`, `.Max()`, `.Count()` riassumono
- `.ToList()` trasforma il risultato in una lista

# Esempio
```csharp
var numeri = new List<int> { 1, 2, 3, 4 };
var doppiPari = numeri.Where(n => n % 2 == 0).Select(n => n * 2).ToList();  // [4, 8]
```

# Esercizio
Completa `ParoleLunghe(parole, min)`: restituisce le parole con **almeno** `min` lettere, scritte in **maiuscolo**.

# Codice
```csharp
public static class Testi {
    public static List<string> ParoleLunghe(List<string> parole, int min) {
        return parole
            .___(p => p.Length ___ min)
            .___(p => p.ToUpper())
            .___();
    }
}
```

# Test
```csharp
eq("almeno 4", Testi.ParoleLunghe(new List<string> { "re", "drago", "elfo", "orco" }, 5), new List<string> { "DRAGO" });
eq("almeno 4 lettere", Testi.ParoleLunghe(new List<string> { "re", "drago", "elfo" }, 4), new List<string> { "DRAGO", "ELFO" });
eq("nessuna", Testi.ParoleLunghe(new List<string> { "a" }, 3), new List<string>());
```

# Suggerimenti
1. Per filtrare si usa `Where`, per trasformare `Select`.
2. "Almeno" si scrive `>=`.
3. Alla fine serve trasformare il risultato in lista: `ToList`.

# Soluzione
```csharp
public static class Testi {
    public static List<string> ParoleLunghe(List<string> parole, int min) {
        return parole
            .Where(p => p.Length >= min)
            .Select(p => p.ToUpper())
            .ToList();
    }
}
```
