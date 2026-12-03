---
title: "Ordinare un array"
type: code
xp: 25
---

# Spiegazione
```csharp
int[] v = { 5, 2, 9 };
Array.Sort(v);                 // { 2, 5, 9 }
Array.Reverse(v);              // { 9, 5, 2 }
int[] c = (int[])v.Clone();    // una copia
```

# Esempio
```csharp
int[] v = { 3, 1, 2 };
Array.Sort(v);
Console.WriteLine(string.Join(", ", v));
```

# Esercizio
Nella classe `Arr` completa `Podio(int[] punteggi)`: un **nuovo** array con i 3 punteggi più alti dal più alto (senza modificare l'originale).

# Codice
```csharp
class Arr
{
    public static int[] Podio(int[] punteggi)
    {
        // scrivi qui
        return punteggi;
    }
}
```

# Test
```csharp
int[] p = { 40, 90, 10, 70, 85 };
eq("podio", Arr.Podio(p), new[] { 90, 85, 70 });
eq("originale", p, new[] { 40, 90, 10, 70, 85 });
```

# Suggerimenti
1. Copia con `(int[])punteggi.Clone()` e ordina la copia.
2. I più alti sono in fondo.

# Soluzione
```csharp
class Arr
{
    public static int[] Podio(int[] punteggi)
    {
        int[] c = (int[])punteggi.Clone();
        Array.Sort(c);
        int n = c.Length;
        return new[] { c[n - 1], c[n - 2], c[n - 3] };
    }
}
```
