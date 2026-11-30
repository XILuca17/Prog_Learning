---
title: Console.WriteLine
type: code
xp: 20
---

# Spiegazione
Nel C# moderno un programma semplice può essere scritto con **istruzioni di primo livello**, senza classi:

```csharp
Console.WriteLine("Ciao!");
```

- `Console.WriteLine(...)` stampa e va a capo; `Console.Write(...)` no
- ogni istruzione finisce con `;`
- l'**interpolazione** inserisce valori nelle stringhe: `$"Ho {anni} anni"` (nota il `$` prima delle virgolette)

# Esempio
```csharp
string eroe = "Ada";
int livello = 4;
Console.WriteLine($"{eroe} è al livello {livello}");
Console.WriteLine($"Il prossimo è il {livello + 1}");
```

# Esercizio
Crea la variabile `string pianeta = "Marte";` e la variabile `int lune = 2;`, poi stampa:

```output
Benvenuto su Marte
Marte ha 2 lune
```

# Codice
```csharp
// scrivi qui

```

# Output atteso
```
Benvenuto su Marte
Marte ha 2 lune
```

# Suggerimenti
1. Dichiara le due variabili con il loro tipo e il `;` finale.
2. Usa l'interpolazione: `Console.WriteLine($"{pianeta} ha {lune} lune");`

# Soluzione
```csharp
string pianeta = "Marte";
int lune = 2;
Console.WriteLine($"Benvenuto su {pianeta}");
Console.WriteLine($"{pianeta} ha {lune} lune");
```
