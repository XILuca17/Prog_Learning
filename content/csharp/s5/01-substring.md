---
title: "Lettere e lunghezza"
type: code
xp: 25
---

# Spiegazione
```csharp
string s = "pixel";
s.Length            // 5
s[0]                // 'p' (un char)
s.Substring(1, 3)   // "ixe" (da 1, lunga 3)
s.Substring(3)      // "el"
s[^1]               // 'l' (l'ultimo)
```

# Esempio
```csharp
string n = "Leonardo";
Console.WriteLine($"{n[0]} {n.Length}");
```

# Esercizio
Nella classe `Testi` completa `Codice(string nome)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).

# Codice
```csharp
class Testi
{
    public static string Codice(string nome)
    {
        // scrivi qui
        return "";
    }
}
```

# Test
```csharp
eq("Leonardo", Testi.Codice("Leonardo"), "Leodo");
eq("Pixel", Testi.Codice("Pixel"), "Pixel");
```

# Suggerimenti
1. Le prime 3: `nome.Substring(0, 3)`.
2. Le ultime 2: `nome.Substring(nome.Length - 2)`.

# Soluzione
```csharp
class Testi
{
    public static string Codice(string nome)
    {
        return nome.Substring(0, 3) + nome.Substring(nome.Length - 2);
    }
}
```
