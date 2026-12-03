---
title: "Boss: il quartiermastro"
type: boss
xp: 120
---

# Spiegazione
Il quartiermastro gestisce l'inventario della nave.

# Esempio
```csharp
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```csharp
class Stiva
{
    // scrivi qui i metodi public static
}
```

# Fase 1
Nella classe `Stiva` scrivi `Conta(int[] v, int x)`.

# Test 1
```csharp
eq("tre 1", Stiva.Conta(new[] { 1, 3, 1, 1 }, 1), 3);
eq("nessuno", Stiva.Conta(new[] { 2 }, 9), 0);
```

# Suggerimenti 1
1. Un foreach e un contatore.
2. Confronta `n == x`.

# Fase 2
Aggiungi `AggiungiUnico(List<string> lista, string oggetto)`: aggiunge solo se manca e restituisce la lista.

# Test 2
```csharp
eq("aggiunto", Stiva.AggiungiUnico(new List<string> { "a" }, "b"), new[] { "a", "b" });
eq("doppione", Stiva.AggiungiUnico(new List<string> { "a" }, "a"), new[] { "a" });
```

# Suggerimenti 2
1. `if (!lista.Contains(oggetto))`
2. Poi `return lista;`

# Fase 3
Aggiungi `UnisciOrdinate(List<int> a, List<int> b)`: una nuova lista con tutti gli elementi, ordinata.

# Test 3
```csharp
eq("unite", Stiva.UnisciOrdinate(new List<int> { 5, 1 }, new List<int> { 3, 9 }), new[] { 1, 3, 5, 9 });
```

# Suggerimenti 3
1. `new List<int>(a)` copia a.
2. `AddRange(b)` e poi `Sort()`.

# Suggerimenti
1. Un foreach e un contatore.
2. Confronta `n == x`.

# Soluzione
```csharp
class Stiva
{
    public static int Conta(int[] v, int x)
    {
        int c = 0;
        foreach (int n in v) if (n == x) c++;
        return c;
    }

    public static List<string> AggiungiUnico(List<string> lista, string oggetto)
    {
        if (!lista.Contains(oggetto)) lista.Add(oggetto);
        return lista;
    }

    public static List<int> UnisciOrdinate(List<int> a, List<int> b)
    {
        var r = new List<int>(a);
        r.AddRange(b);
        r.Sort();
        return r;
    }
}
```
