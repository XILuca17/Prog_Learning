---
title: "Confrontare stringhe"
type: code
xp: 25
---

# Spiegazione
In C# `==` tra stringhe confronta il **testo** (non come in Java!). Per ignorare maiuscole e minuscole si usa `string.Equals` con `StringComparison.OrdinalIgnoreCase`; `Trim()` toglie gli spazi ai lati:

```csharp
"ciao" == "ciao"                                                  // true
string.Equals("Ciao", "CIAO", StringComparison.OrdinalIgnoreCase)  // true
"  re ".Trim()                                                    // "re"
```

# Esempio
```csharp
string s = "drago";
Console.WriteLine(s == "drago");
```

# Esercizio
Nella classe `Testi` completa `StessaParola(string a, string b)`: vero se sono uguali ignorando maiuscole e spazi ai lati.

# Codice
```csharp
class Testi
{
    public static bool StessaParola(string a, string b)
    {
        // scrivi qui
        return a == b;
    }
}
```

# Test
```csharp
eq("maiuscole", Testi.StessaParola("Drago", "DRAGO"), true);
eq("spazi", Testi.StessaParola("  elfo ", "Elfo"), true);
eq("diverse", Testi.StessaParola("orco", "orchi"), false);
```

# Suggerimenti
1. `a.Trim()` toglie gli spazi ai lati.
2. `StringComparison.OrdinalIgnoreCase`

# Soluzione
```csharp
class Testi
{
    public static bool StessaParola(string a, string b)
    {
        return string.Equals(a.Trim(), b.Trim(), StringComparison.OrdinalIgnoreCase);
    }
}
```
