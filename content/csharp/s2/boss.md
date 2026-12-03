---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi rispetta le regole.

# Esempio
```csharp
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```csharp
class Ponte
{
    // scrivi qui i metodi public static
}
```

# Fase 1
Nella classe `Ponte` scrivi `Pedaggio(int eta)`: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.

# Test 1
```csharp
eq("bambino", Ponte.Pedaggio(6), 0);
eq("adulto", Ponte.Pedaggio(30), 5);
eq("10 anni", Ponte.Pedaggio(10), 5);
eq("anziano", Ponte.Pedaggio(70), 2);
```

# Suggerimenti 1
1. Una catena di `if` / `else if`.
2. Attenzione ai confini.

# Fase 2
Aggiungi `PuoPassare(int eta, int monete)` (un `bool`).

# Test 2
```csharp
eq("bastano", Ponte.PuoPassare(30, 5), true);
eq("non bastano", Ponte.PuoPassare(30, 4), false);
```

# Suggerimenti 2
1. `return monete >= Pedaggio(eta);`
2. Riusa `Pedaggio`.

# Fase 3
Aggiungi `Messaggio(int eta, int monete)`: `"Passa pure"` oppure `"Ti mancano N monete"`.

# Test 3
```csharp
eq("passa", Ponte.Messaggio(30, 9), "Passa pure");
eq("mancano", Ponte.Messaggio(30, 2), "Ti mancano 3 monete");
```

# Suggerimenti 3
1. Un ternario con `PuoPassare`.
2. `$"Ti mancano {Pedaggio(eta) - monete} monete"`

# Suggerimenti
1. Una catena di `if` / `else if`.
2. Attenzione ai confini.

# Soluzione
```csharp
class Ponte
{
    public static int Pedaggio(int eta)
    {
        if (eta < 10) return 0;
        else if (eta >= 65) return 2;
        return 5;
    }

    public static bool PuoPassare(int eta, int monete)
    {
        return monete >= Pedaggio(eta);
    }

    public static string Messaggio(int eta, int monete)
    {
        return PuoPassare(eta, monete) ? "Passa pure" : $"Ti mancano {Pedaggio(eta) - monete} monete";
    }
}
```
