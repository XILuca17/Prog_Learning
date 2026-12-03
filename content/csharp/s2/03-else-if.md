---
title: "Più casi: else if"
type: code
xp: 25
---

# Spiegazione
```csharp
if (voto >= 9) return "ottimo";
else if (voto >= 6) return "sufficiente";
return "insufficiente";
```

# Esempio
```csharp
int t = 18;
if (t > 25) Console.WriteLine("caldo");
else if (t > 15) Console.WriteLine("mite");
else Console.WriteLine("freddo");
```

# Esercizio
Nella classe `Regole` completa `Rango(int punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.

# Codice
```csharp
class Regole
{
    public static string Rango(int punti)
    {
        // scrivi qui
        return "";
    }
}
```

# Test
```csharp
eq("95", Regole.Rango(95), "oro");
eq("70", Regole.Rango(70), "argento");
eq("55", Regole.Rango(55), "bronzo");
eq("10", Regole.Rango(10), "nessuno");
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. L'ultimo `return` copre il resto.

# Soluzione
```csharp
class Regole
{
    public static string Rango(int punti)
    {
        if (punti >= 90) return "oro";
        else if (punti >= 70) return "argento";
        else if (punti >= 50) return "bronzo";
        return "nessuno";
    }
}
```
