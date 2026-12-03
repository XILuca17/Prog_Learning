---
title: "Boss: il bibliotecario oscuro"
type: boss
xp: 120
---

# Spiegazione
Il bibliotecario archivia tutto in dizionari.

# Esempio
```csharp
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```csharp
class Biblioteca
{
    // scrivi qui i metodi public static
}
```

# Fase 1
Nella classe `Biblioteca` scrivi `PerIniziale(List<string> nomi)` → `Dictionary<char, List<string>>` (nell'ordine originale).

# Test 1
```csharp
var g = Biblioteca.PerIniziale(new List<string> { "Ada", "Bob", "Alan" });
eq("A", g['A'], new[] { "Ada", "Alan" });
eq("B", g['B'], new[] { "Bob" });
```

# Suggerimenti 1
1. Se la chiave manca, crea una lista nuova.
2. `g[n[0]].Add(n)`

# Fase 2
Aggiungi `PiuFrequente(List<string> v)` (a parità, il primo in ordine alfabetico).

# Test 2
```csharp
eq("frequente", Biblioteca.PiuFrequente(new List<string> { "b", "a", "b", "a", "c" }), "a");
```

# Suggerimenti 2
1. Conta in un `SortedDictionary` (già ordinato).
2. Aggiorna solo se il conteggio è strettamente maggiore.

# Fase 3
Aggiungi `Mancanti(List<string> richiesti, List<string> posseduti)`: i richiesti non posseduti, ordinati e senza doppioni.

# Test 3
```csharp
eq("mancanti", Biblioteca.Mancanti(new List<string> { "mappa", "corda", "torcia", "mappa" }, new List<string> { "corda" }), new[] { "mappa", "torcia" });
```

# Suggerimenti 3
1. Un `SortedSet<string>` con i richiesti.
2. `ExceptWith(posseduti)` e poi `new List<string>(set)`.

# Suggerimenti
1. Se la chiave manca, crea una lista nuova.
2. `g[n[0]].Add(n)`

# Soluzione
```csharp
class Biblioteca
{
    public static Dictionary<char, List<string>> PerIniziale(List<string> nomi)
    {
        var g = new Dictionary<char, List<string>>();
        foreach (string n in nomi)
        {
            if (!g.ContainsKey(n[0])) g[n[0]] = new List<string>();
            g[n[0]].Add(n);
        }
        return g;
    }

    public static string PiuFrequente(List<string> v)
    {
        var c = new SortedDictionary<string, int>(StringComparer.Ordinal);
        foreach (string x in v) c[x] = c.GetValueOrDefault(x) + 1;
        string best = null;
        int n = 0;
        foreach (var (k, val) in c)
        {
            if (val > n)
            {
                best = k;
                n = val;
            }
        }
        return best;
    }

    public static List<string> Mancanti(List<string> richiesti, List<string> posseduti)
    {
        var s = new SortedSet<string>(richiesti, StringComparer.Ordinal);
        s.ExceptWith(posseduti);
        return new List<string>(s);
    }
}
```
