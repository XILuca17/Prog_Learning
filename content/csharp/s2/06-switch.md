---
title: "Scegliere tra tanti: switch"
type: code
xp: 25
---

# Spiegazione
L'**espressione switch** sceglie un valore in base ai casi; `_` è il caso "tutto il resto":

```csharp
string tipo = giorno switch
{
    6 or 7 => "weekend",
    1 => "lunedì",
    _ => "feriale",
};
```

Funziona anche con le `string`.

# Esempio
```csharp
int voto = 7;
string g = voto switch
{
    9 or 10 => "ottimo",
    >= 6 => "buono",
    _ => "da rifare",
};
Console.WriteLine(g);
```

# Esercizio
Nella classe `Regole` completa `Valore(string rarita)` con un'espressione `switch`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.

# Codice
```csharp
class Regole
{
    public static int Valore(string rarita)
    {
        // scrivi qui
        return -1;
    }
}
```

# Test
```csharp
eq("comune", Regole.Valore("comune"), 1);
eq("raro", Regole.Valore("raro"), 5);
eq("leggendario", Regole.Valore("leggendario"), 20);
eq("altro", Regole.Valore("boh"), 0);
```

# Suggerimenti
1. `return rarita switch { ... };`
2. Più valori nello stesso caso con `or`.

# Soluzione
```csharp
class Regole
{
    public static int Valore(string rarita)
    {
        return rarita switch
        {
            "comune" => 1,
            "raro" => 5,
            "epico" or "leggendario" => 20,
            _ => 0,
        };
    }
}
```
