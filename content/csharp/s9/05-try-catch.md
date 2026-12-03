---
title: "Gestire gli errori: try e catch"
type: code
xp: 25
---

# Spiegazione
Quando qualcosa va storto C# **lancia un'eccezione**. Con `try`/`catch` la si cattura invece di far fermare il programma:

```csharp
try
{
    int n = int.Parse("ciao");
}
catch (FormatException)
{
    Console.WriteLine("non è un numero");
}
```

`finally` (facoltativo) viene eseguito sempre.

# Esempio
```csharp
try
{
    int[] v = new int[2];
    v[5] = 1;
}
catch (IndexOutOfRangeException)
{
    Console.WriteLine("fuori dall'array");
}
```

# Esercizio
Nella classe `Sicuro` completa `Dividi(int a, int b)`: il risultato di `a / b`, oppure 0 se `b` è zero, **catturando** la `DivideByZeroException` (senza controllare `b` con un `if`).

# Codice
```csharp
class Sicuro
{
    public static int Dividi(int a, int b)
    {
        // scrivi qui
        return a / b;
    }
}
```

# Test
```csharp
eq("normale", Sicuro.Dividi(17, 5), 3);
eq("per zero", Sicuro.Dividi(4, 0), 0);
```

# Suggerimenti
1. Metti `return a / b;` nel `try`.
2. Nel `catch (DivideByZeroException)`, `return 0;`

# Soluzione
```csharp
class Sicuro
{
    public static int Dividi(int a, int b)
    {
        try
        {
            return a / b;
        }
        catch (DivideByZeroException)
        {
            return 0;
        }
    }
}
```
