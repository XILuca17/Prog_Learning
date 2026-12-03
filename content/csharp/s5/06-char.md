---
title: "Caratteri e numeri"
type: code
xp: 25
---

# Spiegazione
- `char.IsDigit(c)`, `char.IsLetter(c)`, `char.ToUpper(c)`
- `int.Parse("42")` → 42 (errore se non è un numero); `int.TryParse` invece restituisce `false`
- `foreach (char c in s)` scorre le lettere

```csharp
foreach (char c in "R2D2")
    if (char.IsDigit(c)) ...
```

# Esempio
```csharp
int n = int.Parse("12");
Console.WriteLine(n * 2 + " " + char.IsLetter('x'));
```

# Esercizio
Nella classe `Testi` completa `SommaCifre(string s)`: la somma di tutte le cifre presenti nel testo (`"R2-D2"` → 4). `c - '0'` dà il valore di una cifra.

# Codice
```csharp
class Testi
{
    public static int SommaCifre(string s)
    {
        // scrivi qui
        return -1;
    }
}
```

# Test
```csharp
eq("R2-D2", Testi.SommaCifre("R2-D2"), 4);
eq("data", Testi.SommaCifre("3/12"), 6);
eq("nessuna", Testi.SommaCifre("ciao"), 0);
```

# Suggerimenti
1. `foreach (char c in s)`
2. `t += c - '0';`

# Soluzione
```csharp
class Testi
{
    public static int SommaCifre(string s)
    {
        int t = 0;
        foreach (char c in s)
        {
            if (char.IsDigit(c)) t += c - '0';
        }
        return t;
    }
}
```
