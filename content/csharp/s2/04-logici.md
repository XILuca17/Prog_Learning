---
title: "Combinare condizioni"
type: code
xp: 25
---

# Spiegazione
`&&` (e), `||` (o), `!` (non):

```csharp
if (eta >= 12 && biglietto) { ... }
if (!piove) { ... }
```

# Esempio
```csharp
bool pioggia = false;
Console.WriteLine(!pioggia);
```

# Esercizio
Nella classe `Regole` completa `PuoEntrare(int eta, bool biglietto)`: vero se l'età è almeno 12 **e** c'è il biglietto, oppure se l'età è almeno 65.

# Codice
```csharp
class Regole
{
    public static bool PuoEntrare(int eta, bool biglietto)
    {
        // scrivi qui
        return false;
    }
}
```

# Test
```csharp
eq("ragazzo con biglietto", Regole.PuoEntrare(14, true), true);
eq("ragazzo senza", Regole.PuoEntrare(14, false), false);
eq("bambino", Regole.PuoEntrare(8, true), false);
eq("anziano", Regole.PuoEntrare(70, false), true);
```

# Suggerimenti
1. Due casi uniti da `||`.
2. Restituisci direttamente l'espressione.

# Soluzione
```csharp
class Regole
{
    public static bool PuoEntrare(int eta, bool biglietto)
    {
        return (eta >= 12 && biglietto) || eta >= 65;
    }
}
```
