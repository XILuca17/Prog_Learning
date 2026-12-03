---
title: "Variabili e tipi"
type: code
xp: 25
---

# Spiegazione
Ogni variabile ha un **tipo**: `int` (interi), `double` (con la virgola), `bool`, `char`, `string`. Con `var` il compilatore lo deduce da solo.

```csharp
int vite = 3;
double prezzo = 2.5;
string nome = "Ada";
var oro = 50;      // int
vite -= 1;
```

# Esempio
```csharp
int oro = 50;
oro += 10;
Console.WriteLine("Oro: " + oro);
```

# Esercizio
Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.

# Codice
```csharp
// scrivi qui
```

# Output atteso
```
Monete: 70
```

# Suggerimenti
1. `int monete = 20;` poi `monete += 15;` e `monete *= 2;`
2. `Console.WriteLine("Monete: " + monete);`

# Soluzione
```csharp
int monete = 20;
monete += 15;
monete *= 2;
Console.WriteLine("Monete: " + monete);
```
