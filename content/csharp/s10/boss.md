---
title: "Boss: il Re di .NET"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss di C# usa tutto il linguaggio moderno.

# Esempio
```csharp
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```csharp
// scrivi qui il record Giocatore e la classe Torneo
```

# Fase 1
Crea il record `Giocatore(string Nome, int Punti)` e la classe `Torneo` con `public static List<string> Classifica(List<Giocatore> v)`: i nomi per punti decrescenti (a parità, alfabetico), con LINQ.

# Test 1
```csharp
eq("classifica", Torneo.Classifica(new List<Giocatore> { new("Bob", 5), new("Zoe", 9), new("Ada", 9) }), new[] { "Ada", "Zoe", "Bob" });
```

# Suggerimenti 1
1. `.OrderByDescending(g => g.Punti).ThenBy(g => g.Nome)`
2. Poi `.Select(g => g.Nome).ToList()`.

# Fase 2
Aggiungi `Migliore(List<Giocatore> v)` (il giocatore con più punti, `null` se la lista è vuota) e `Media(List<Giocatore> v)` (0 se vuota).

# Test 2
```csharp
eq("migliore", Torneo.Migliore(new List<Giocatore> { new("Bob", 5), new("Ada", 9) })?.Nome, "Ada");
eq("vuoto", Torneo.Migliore(new List<Giocatore>()), null);
eq("media", Torneo.Media(new List<Giocatore> { new("a", 4), new("b", 6) }), 5.0);
eq("media vuota", Torneo.Media(new List<Giocatore>()), 0.0);
```

# Suggerimenti 2
1. `.OrderByDescending(g => g.Punti).FirstOrDefault()`
2. `v.Count == 0 ? 0 : v.Average(g => g.Punti)`

# Fase 3
Aggiungi `Promossi(List<Giocatore> v, int soglia)`: i nomi di chi ha almeno la soglia, nell'ordine originale.

# Test 3
```csharp
eq("promossi", Torneo.Promossi(new List<Giocatore> { new("Ada", 9), new("Bob", 3), new("Cid", 6) }, 6), new[] { "Ada", "Cid" });
```

# Suggerimenti 3
1. `.Where(g => g.Punti >= soglia)`
2. `.Select(g => g.Nome).ToList()`

# Suggerimenti
1. `.OrderByDescending(g => g.Punti).ThenBy(g => g.Nome)`
2. Poi `.Select(g => g.Nome).ToList()`.

# Soluzione
```csharp
record Giocatore(string Nome, int Punti);

class Torneo
{
    public static List<string> Classifica(List<Giocatore> v)
    {
        return v.OrderByDescending(g => g.Punti).ThenBy(g => g.Nome, StringComparer.Ordinal).Select(g => g.Nome).ToList();
    }

    public static Giocatore Migliore(List<Giocatore> v)
    {
        return v.OrderByDescending(g => g.Punti).FirstOrDefault();
    }

    public static double Media(List<Giocatore> v)
    {
        return v.Count == 0 ? 0 : v.Average(g => g.Punti);
    }

    public static List<string> Promossi(List<Giocatore> v, int soglia)
    {
        return v.Where(g => g.Punti >= soglia).Select(g => g.Nome).ToList();
    }
}
```
