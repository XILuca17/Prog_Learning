---
title: "Leggere il codice"
type: predict
xp: 20
---

# Spiegazione
Ricorda: tra interi `/` è intera; `Write` non va a capo; `+` tra testo e numeri si legge **da sinistra**: `"a" + 1 + 2` è `"a12"`, ma `1 + 2 + "a"` è `"3a"`. I `bool` si stampano `True` e `False`.

# Esempio
```csharp
Console.Write("a");
Console.WriteLine("b");
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```csharp
int x = 7, y = 2;
Console.WriteLine(x / y);
Console.WriteLine(x % y);
Console.WriteLine("r" + x + y);
Console.WriteLine(x + y + "r");
Console.WriteLine(x > y);
Console.Write("A");
Console.WriteLine("B");
```

# Suggerimenti
1. `"r" + 7 + 2` diventa `"r72"`.
2. `7 + 2 + "r"` diventa `"9r"`.

# Soluzione
```
3
1
r72
9r
True
AB
```
