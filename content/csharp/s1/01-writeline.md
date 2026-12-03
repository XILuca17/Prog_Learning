---
title: "Il primo programma"
type: code
xp: 25
---

# Spiegazione
In C# moderno si può scrivere il codice direttamente, senza dichiarare classi. Per stampare una riga si usa `Console.WriteLine`:

```csharp
Console.WriteLine("Ciao!");
Console.WriteLine(3 * 7);
```

Ogni istruzione finisce con `;`.

# Esempio
```csharp
Console.WriteLine("Benvenuto in PixelCode");
```

# Esercizio
Stampa due righe: `Ciao, mondo!` e poi `Il risultato è 21` (calcola `3 * 7` nel codice, unendolo al testo con `+`).

# Codice
```csharp
// scrivi qui
```

# Output atteso
```
Ciao, mondo!
Il risultato è 21
```

# Suggerimenti
1. `Console.WriteLine("Il risultato è " + 3 * 7);`
2. Il `+` tra testo e numero unisce.

# Soluzione
```csharp
Console.WriteLine("Ciao, mondo!");
Console.WriteLine("Il risultato è " + 3 * 7);
```
