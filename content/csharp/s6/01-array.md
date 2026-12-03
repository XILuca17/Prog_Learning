---
title: "Array"
type: code
xp: 25
---

# Spiegazione
Un **array** ha una lunghezza fissa e gli indici partono da 0:

```csharp
int[] voti = { 7, 9, 6 };
voti[0]         // 7
voti.Length     // 3
voti[^1]        // 6 (l'ultimo)
int[] vuoti = new int[5];   // cinque zeri
```

# Esempio
```csharp
int[] n = { 4, 8, 15 };
Console.WriteLine(n[1] + n[2]);
```

# Esercizio
Nella classe `Arr` completa `Ultimo(int[] v)`: l'ultimo elemento, oppure -1 se l'array è vuoto.

# Codice
```csharp
class Arr
{
    public static int Ultimo(int[] v)
    {
        // scrivi qui
        return 0;
    }
}
```

# Test
```csharp
eq("tre", Arr.Ultimo(new[] { 4, 8, 15 }), 15);
eq("vuoto", Arr.Ultimo(new int[0]), -1);
```

# Suggerimenti
1. `v.Length == 0`
2. L'ultimo è `v[v.Length - 1]` (o `v[^1]`).

# Soluzione
```csharp
class Arr
{
    public static int Ultimo(int[] v)
    {
        if (v.Length == 0) return -1;
        return v[v.Length - 1];
    }
}
```
