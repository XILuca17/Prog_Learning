---
title: "Ricorsione"
type: code
xp: 25
---

# Spiegazione
Un metodo **ricorsivo** chiama sé stesso su un problema più piccolo, fino a un caso base:

```csharp
public static int Fattoriale(int n)
{
    if (n <= 1) return 1;
    return n * Fattoriale(n - 1);
}
```

# Esempio
```csharp
static int Somma(int n) => n == 0 ? 0 : n + Somma(n - 1);
```

# Esercizio
Nella classe `Ric` scrivi `Potenza(int b, int e)` e `Fib(int n)` in modo ricorsivo.

# Codice
```csharp
class Ric
{
    public static int Potenza(int b, int e)
    {
        // scrivi qui
        return 0;
    }

    public static int Fib(int n)
    {
        // scrivi qui
        return -1;
    }
}
```

# Test
```csharp
eq("2^10", Ric.Potenza(2, 10), 1024);
eq("3^0", Ric.Potenza(3, 0), 1);
eq("fib 10", Ric.Fib(10), 55);
eq("fib 0", Ric.Fib(0), 0);
```

# Suggerimenti
1. `Potenza`: caso base `e == 0`.
2. `Fib`: casi base `n < 2`.

# Soluzione
```csharp
class Ric
{
    public static int Potenza(int b, int e)
    {
        if (e == 0) return 1;
        return b * Potenza(b, e - 1);
    }

    public static int Fib(int n)
    {
        if (n < 2) return n;
        return Fib(n - 1) + Fib(n - 2);
    }
}
```
