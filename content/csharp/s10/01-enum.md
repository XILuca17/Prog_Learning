---
title: "Costanti con nome: enum"
type: code
xp: 25
---

# Spiegazione
Un `enum` è un tipo con un numero fisso di valori, che sotto sono numeri (0, 1, 2…):

```csharp
enum Direzione { Nord, Est, Sud, Ovest }

var d = Direzione.Est;
(int)d                          // 1
(Direzione)(((int)d + 1) % 4)   // Sud
```

# Esempio
```csharp
enum Semaforo { Rosso, Giallo, Verde }
Console.WriteLine((int)Semaforo.Verde);
```

# Esercizio
Dato `enum Direzione { Nord, Est, Sud, Ovest }`, nella classe `Bussola` scrivi `Destra(Direzione d)` e `Opposta(Direzione d)`.

# Codice
```csharp
enum Direzione { Nord, Est, Sud, Ovest }

class Bussola
{
    // scrivi qui Destra e Opposta
}
```

# Test
```csharp
eq("nord → est", Bussola.Destra(Direzione.Nord), Direzione.Est);
eq("ovest → nord", Bussola.Destra(Direzione.Ovest), Direzione.Nord);
eq("opposta", Bussola.Opposta(Direzione.Est), Direzione.Ovest);
```

# Suggerimenti
1. Converti in `int`, fai il calcolo, riconverti in `Direzione`.
2. `(Direzione)(((int)d + 1) % 4)`

# Soluzione
```csharp
enum Direzione { Nord, Est, Sud, Ovest }

class Bussola
{
    public static Direzione Destra(Direzione d) => (Direzione)(((int)d + 1) % 4);

    public static Direzione Opposta(Direzione d) => (Direzione)(((int)d + 2) % 4);
}
```
