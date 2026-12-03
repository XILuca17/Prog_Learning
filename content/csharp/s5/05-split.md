---
title: "Spezzare e unire: Split e Join"
type: code
xp: 25
---

# Spiegazione
- `s.Split(' ')` spezza in un array di `string`; con `StringSplitOptions.RemoveEmptyEntries` salta i pezzi vuoti (spazi doppi)
- `string.Join("-", parti)` unisce

```csharp
string[] p = "a,b,c".Split(',');
string.Join(" / ", p)   // "a / b / c"
"  a  b ".Split(' ', StringSplitOptions.RemoveEmptyEntries)   // ["a", "b"]
```

# Esempio
```csharp
string[] p = "rosso verde blu".Split(' ');
Console.WriteLine(p.Length + " " + string.Join("+", p));
```

# Esercizio
Nella classe `Testi` completa `Slug(string titolo)`: minuscolo e parole unite da trattini (`"  Il Drago  Rosso "` → `"il-drago-rosso"`).

# Codice
```csharp
class Testi
{
    public static string Slug(string titolo)
    {
        // scrivi qui
        return "";
    }
}
```

# Test
```csharp
eq("titolo", Testi.Slug("  Il Drago  Rosso "), "il-drago-rosso");
eq("una parola", Testi.Slug("Pixel"), "pixel");
```

# Suggerimenti
1. `ToLower()` e poi `Split` saltando i vuoti.
2. `string.Join("-", ...)`

# Soluzione
```csharp
class Testi
{
    public static string Slug(string titolo)
    {
        return string.Join("-", titolo.ToLower().Split(' ', StringSplitOptions.RemoveEmptyEntries));
    }
}
```
