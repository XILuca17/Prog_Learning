---
title: "Vero o falso: bool"
type: code
xp: 25
---

# Spiegazione
I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `bool`: `true` o `false`.

```csharp
int vite = 0;
bool sconfitto = vite == 0;   // true
```

# Esempio
```csharp
Console.WriteLine(5 > 3);   // True
```

# Esercizio
Nella classe `Regole` completa `Sconfitto(int vite)`: vero se le vite sono 0 o meno.

# Codice
```csharp
class Regole
{
    public static bool Sconfitto(int vite)
    {
        // scrivi qui
        return false;
    }
}
```

# Test
```csharp
eq("0 vite", Regole.Sconfitto(0), true);
eq("3 vite", Regole.Sconfitto(3), false);
eq("-1", Regole.Sconfitto(-1), true);
```

# Suggerimenti
1. `return vite <= 0;`
2. Il confronto è già un `bool`.

# Soluzione
```csharp
class Regole
{
    public static bool Sconfitto(int vite)
    {
        return vite <= 0;
    }
}
```
