---
title: "break e continue"
type: code
xp: 25
---

# Spiegazione
- `break` esce dal ciclo
- `continue` salta al giro dopo

# Esempio
```csharp
for (int i = 1; i <= 10; i++)
{
    if (i % 2 == 0) continue;
    if (i > 7) break;
    Console.Write(i + " ");
}
```

# Esercizio
Nella classe `Cicli` completa `PrimoDivisore(int n)`: il più piccolo divisore di n maggiore di 1 (per un primo è n). Usa `break`.

# Codice
```csharp
class Cicli
{
    public static int PrimoDivisore(int n)
    {
        // scrivi qui
        return 0;
    }
}
```

# Test
```csharp
eq("91", Cicli.PrimoDivisore(91), 7);
eq("primo", Cicli.PrimoDivisore(13), 13);
eq("pari", Cicli.PrimoDivisore(100), 2);
```

# Suggerimenti
1. Dichiara `d` fuori dal `for`.
2. Appena `n % d == 0`, `break`.

# Soluzione
```csharp
class Cicli
{
    public static int PrimoDivisore(int n)
    {
        int d;
        for (d = 2; d < n; d++)
        {
            if (n % d == 0) break;
        }
        return d;
    }
}
```
