---
title: "Costruire testo: StringBuilder"
type: code
xp: 25
---

# Spiegazione
Le `string` non si possono modificare: ogni `+` ne crea una nuova. Per costruire un testo pezzo per pezzo si usa `StringBuilder` (in `System.Text`):

```csharp
var sb = new StringBuilder();
for (int i = 0; i < 3; i++) sb.Append("ab");
sb.Append('!');
string s = sb.ToString();
```

# Esempio
```csharp
var sb = new StringBuilder("pixel");
sb.Insert(0, ">> ");
Console.WriteLine(sb);
```

# Esercizio
Nella classe `Testi` completa `Quadrato(int n)`: n righe di n `#` separate da `"\n"` (senza a capo finale), con uno `StringBuilder`.

# Codice
```csharp
class Testi
{
    public static string Quadrato(int n)
    {
        // scrivi qui
        return "";
    }
}
```

# Test
```csharp
eq("2", Testi.Quadrato(2), "##\n##");
eq("3", Testi.Quadrato(3), "###\n###\n###");
eq("0", Testi.Quadrato(0), "");
```

# Suggerimenti
1. `sb.Append('#')` in un ciclo annidato.
2. Aggiungi `"\n"` solo tra le righe.

# Soluzione
```csharp
class Testi
{
    public static string Quadrato(int n)
    {
        var sb = new StringBuilder();
        for (int r = 0; r < n; r++)
        {
            if (r > 0) sb.Append("\n");
            for (int c = 0; c < n; c++) sb.Append('#');
        }
        return sb.ToString();
    }
}
```
