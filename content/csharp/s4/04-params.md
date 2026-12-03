---
title: "Quanti argomenti vuoi: params"
type: code
xp: 25
---

# Spiegazione
Con `params` un metodo accetta **quanti argomenti vuoi**; dentro, sono un array:

```csharp
public static int Somma(params int[] numeri)
{
    int t = 0;
    foreach (int n in numeri) t += n;
    return t;
}
Somma(1, 2, 3);   // 6
Somma();          // 0
```

# Esempio
```csharp
static void Saluta(params string[] nomi)
{
    foreach (var n in nomi) Console.WriteLine("Ciao " + n);
}
```

# Esercizio
Nella classe `Num` scrivi `Massimo(int primo, params int[] altri)`.

# Codice
```csharp
class Num
{
    // scrivi qui il metodo Massimo
}
```

# Test
```csharp
eq("tre numeri", Num.Massimo(3, 9, 2), 9);
eq("uno solo", Num.Massimo(-4), -4);
```

# Suggerimenti
1. `altri` è un `int[]`.
2. Parti da `m = primo`.

# Soluzione
```csharp
class Num
{
    public static int Massimo(int primo, params int[] altri)
    {
        int m = primo;
        foreach (int n in altri)
        {
            if (n > m) m = n;
        }
        return m;
    }
}
```
