---
title: "Divisione intera e cast"
type: code
xp: 25
---

# Spiegazione
Tra due `int`, `/` è una divisione **intera** e `%` dà il resto. Per i decimali serve un `double`: si converte con un **cast** `(double)`.

Per farlo controllare dal gioco, scriverai dei **metodi** `public static` dentro una classe; si chiamano con `Classe.Metodo(...)`:

```csharp
class Conti
{
    public static double Media(int a, int b)
    {
        return (double)(a + b) / 2;
    }
}
```

# Esempio
```csharp
Console.WriteLine(17 / 5);     // 3
Console.WriteLine(17 % 5);     // 2
Console.WriteLine(17 / 5.0);   // 3.4
```

# Esercizio
Nella classe `Conti` completa `MinutiAvanzati(int totale)` (i minuti che restano tolte le ore piene) e `Media(int a, int b)` (con la virgola).

# Codice
```csharp
class Conti
{
    public static int MinutiAvanzati(int totale)
    {
        // scrivi qui
        return -1;
    }

    public static double Media(int a, int b)
    {
        // scrivi qui
        return 0;
    }
}
```

# Test
```csharp
eq("135 minuti", Conti.MinutiAvanzati(135), 15);
eq("60 minuti", Conti.MinutiAvanzati(60), 0);
eq("media 3 e 4", Conti.Media(3, 4), 3.5);
```

# Suggerimenti
1. `totale % 60`
2. `(double)(a + b) / 2`

# Soluzione
```csharp
class Conti
{
    public static int MinutiAvanzati(int totale)
    {
        return totale % 60;
    }

    public static double Media(int a, int b)
    {
        return (double)(a + b) / 2;
    }
}
```
