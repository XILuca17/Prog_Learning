---
title: LINQ
type: code
xp: 40
---

# Spiegazione
**LINQ** (Language Integrated Query) permette di interrogare qualsiasi collezione come un database:

```csharp
using System.Linq;

var numeri = new List<int> { 5, 3, 8, 1, 9 };
numeri.Where(n => n > 4)              // filtra: 5, 8, 9
      .Select(n => n * 10)            // trasforma: 50, 80, 90
      .OrderByDescending(n => n)      // ordina
      .ToList();                      // materializza in una lista

numeri.Sum();  numeri.Max();  numeri.Average();  numeri.Count(n => n % 2 == 0);
numeri.Any(n => n > 8);  numeri.All(n => n > 0);
numeri.First(n => n > 4);             // eccezione se non c'è
numeri.FirstOrDefault(n => n > 100);  // 0 (il default) se non c'è
numeri.Distinct();  numeri.Take(2);  numeri.Skip(1);
parole.OrderBy(p => p.Length).ThenBy(p => p);
```

LINQ è **pigro**: la query viene eseguita solo quando servono i risultati (`ToList`, `foreach`, `Sum`...).

# Esempio
```csharp
var nomiLunghi = nomi.Where(n => n.Length > 3).Select(n => n.ToUpper()).ToList();
```

# Esercizio
Con il record `Mostro(string Nome, int Livello, string Elemento)` scrivi in `Bestiario` (usando LINQ):

1. `List<string> Forti(List<Mostro> m, int min)` → nomi dei mostri con livello ≥ min, dal livello più alto (a parità per nome)
2. `double LivelloMedio(List<Mostro> m, string elemento)` → 0 se non ce ne sono
3. `string PiuDebole(List<Mostro> m)` → il nome del mostro con livello minimo (`null` se la lista è vuota)
4. `List<string> Elementi(List<Mostro> m)` → gli elementi distinti in ordine alfabetico

# Codice
```csharp
record Mostro(string Nome, int Livello, string Elemento);

static class Bestiario {
    // scrivi qui
}
```

# Test
```csharp
var m = new List<Mostro> {
    new("Slime", 2, "acqua"), new("Fenice", 9, "fuoco"), new("Golem", 7, "terra"),
    new("Salamandra", 7, "fuoco"), new("Ondina", 4, "acqua") };
eq("forti", Bestiario.Forti(m, 7), new List<string> { "Fenice", "Golem", "Salamandra" });
eq("media fuoco", Bestiario.LivelloMedio(m, "fuoco"), 8.0);
eq("media aria", Bestiario.LivelloMedio(m, "aria"), 0.0);
eq("più debole", Bestiario.PiuDebole(m), "Slime");
eq("nessuno", Bestiario.PiuDebole(new List<Mostro>()), null);
eq("elementi", Bestiario.Elementi(m), new List<string> { "acqua", "fuoco", "terra" });
```

# Suggerimenti
1. `m.Where(x => x.Livello >= min).OrderByDescending(x => x.Livello).ThenBy(x => x.Nome).Select(x => x.Nome).ToList()`
2. Filtra per elemento e controlla con `Any()` prima di `Average(x => x.Livello)`.
3. `m.OrderBy(x => x.Livello).FirstOrDefault()?.Nome` restituisce null se la lista è vuota.

# Soluzione
```csharp
record Mostro(string Nome, int Livello, string Elemento);

static class Bestiario {
    public static List<string> Forti(List<Mostro> m, int min) =>
        m.Where(x => x.Livello >= min).OrderByDescending(x => x.Livello).ThenBy(x => x.Nome).Select(x => x.Nome).ToList();

    public static double LivelloMedio(List<Mostro> m, string elemento) {
        var filtro = m.Where(x => x.Elemento == elemento).ToList();
        return filtro.Any() ? filtro.Average(x => x.Livello) : 0;
    }

    public static string PiuDebole(List<Mostro> m) => m.OrderBy(x => x.Livello).FirstOrDefault()?.Nome;

    public static List<string> Elementi(List<Mostro> m) => m.Select(x => x.Elemento).Distinct().OrderBy(e => e).ToList();
}
```
