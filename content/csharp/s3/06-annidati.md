---
title: "Cicli annidati"
type: code
xp: 25
---

# Spiegazione
```csharp
for (int r = 1; r <= 2; r++)
{
    for (int c = 1; c <= 3; c++) Console.Write(r * c + " ");
    Console.WriteLine();
}
```

# Esempio
```csharp
for (int i = 1; i <= 3; i++) Console.WriteLine(new string('*', i));
```

# Esercizio
Stampa la piramide rovesciata di 4 righe (`****`, `***`, `**`, `*`) con **due cicli annidati**.

# Codice
```csharp
// scrivi qui
```

# Output atteso
```
****
***
**
*
```

# Suggerimenti
1. Il ciclo esterno scende da 4 a 1.
2. Quello interno stampa `*` con `Write` (senza a capo).

# Soluzione
```csharp
for (int r = 4; r >= 1; r--)
{
    for (int c = 0; c < r; c++)
    {
        Console.Write("*");
    }
    Console.WriteLine();
}
```
