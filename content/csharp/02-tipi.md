---
title: Tipi e var
type: predict
xp: 20
---

# Spiegazione
C# è fortemente tipizzato: `int`, `double`, `bool`, `char`, `string`…

Con `var` il compilatore deduce il tipo da solo: `var n = 5;` è un `int`.

- divisione tra `int` → intera: `7 / 2` = `3`
- `%` è il resto
- `Math.Max`, `Math.Pow`, `Math.Round` sono funzioni matematiche pronte
- le stringhe hanno metodi come `.Length`, `.ToUpper()`, `.Contains(...)`

# Esempio
```csharp
var x = 10;
var y = 3;
Console.WriteLine(x / y);          // 3
Console.WriteLine((double)x / y);  // 3.3333333333333335
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```csharp
var a = 14;
var b = 4;
Console.WriteLine(a / b);
Console.WriteLine(a % b);
Console.WriteLine(Math.Max(a, b * 5));
var parola = "drago";
Console.WriteLine($"{parola.ToUpper()} {parola.Length}");
Console.WriteLine(parola.Contains("rag"));
```

# Suggerimenti
1. 14 / 4 tra interi fa 3 con resto 2.
2. `Math.Max(14, 20)` restituisce il più grande.
3. `Contains` restituisce un `bool`: C# lo stampa come `True` o `False` (con la maiuscola!).

# Soluzione
```
3
2
20
DRAGO 5
True
```
