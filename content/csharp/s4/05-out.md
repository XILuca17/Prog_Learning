---
title: "Più risultati: out"
type: code
xp: 25
---

# Spiegazione
Un parametro `out` permette a un metodo di **restituire più valori**: il metodo è obbligato ad assegnarlo.

```csharp
public static void Dividi(int a, int b, out int q, out int r)
{
    q = a / b;
    r = a % b;
}
Dividi(17, 5, out int q, out int r);   // q = 3, r = 2
```

Lo usa anche `int.TryParse("42", out int n)`.

# Esempio
```csharp
if (int.TryParse("12", out int n)) Console.WriteLine(n * 2);
```

# Esercizio
Nella classe `Stat` scrivi `void MinMax(int[] v, out int min, out int max)`.

# Codice
```csharp
class Stat
{
    // scrivi qui il metodo MinMax
}
```

# Test
```csharp
Stat.MinMax(new[] { 4, -2, 9, 3 }, out int a, out int b);
eq("min", a, -2);
eq("max", b, 9);
Stat.MinMax(new[] { 7 }, out a, out b);
eq("uno solo", a + b, 14);
```

# Suggerimenti
1. Assegna `min` e `max` al primo elemento.
2. Poi aggiornali in un `foreach`.

# Soluzione
```csharp
class Stat
{
    public static void MinMax(int[] v, out int min, out int max)
    {
        min = v[0];
        max = v[0];
        foreach (int x in v)
        {
            if (x < min) min = x;
            if (x > max) max = x;
        }
    }
}
```
