---
title: "L'operatore ternario"
type: code
xp: 25
---

# Spiegazione
`condizione ? a : b` vale `a` se la condizione è vera, altrimenti `b`:

```csharp
int max = a > b ? a : b;
string s = n % 2 == 0 ? "pari" : "dispari";
```

# Esempio
```csharp
int n = 7;
Console.WriteLine(n % 2 == 0 ? "pari" : "dispari");
```

# Esercizio
Nella classe `Regole` completa `Massimo3(int a, int b, int c)` con l'operatore ternario.

# Codice
```csharp
class Regole
{
    public static int Massimo3(int a, int b, int c)
    {
        // scrivi qui
        return 0;
    }
}
```

# Test
```csharp
eq("in mezzo", Regole.Massimo3(3, 9, 4), 9);
eq("ultimo", Regole.Massimo3(1, 2, 3), 3);
eq("primo", Regole.Massimo3(5, 5, -1), 5);
```

# Suggerimenti
1. Prima il massimo tra `a` e `b`.
2. Poi confrontalo con `c`.

# Soluzione
```csharp
class Regole
{
    public static int Massimo3(int a, int b, int c)
    {
        int m = a > b ? a : b;
        return m > c ? m : c;
    }
}
```
