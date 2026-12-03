---
title: "Testo: interpolazione"
type: code
xp: 25
---

# Spiegazione
Con il `$` davanti alle virgolette si mettono valori dentro il testo tra `{ }`. Dopo i `:` si può dare un formato, ad esempio `F2` per due decimali:

```csharp
string nome = "Ada";
int lv = 7;
$"{nome} lv{lv}"            // "Ada lv7"
$"{2.5:F2}"                 // "2.50"
```

# Esempio
```csharp
string nome = "Luna";
Console.WriteLine($"{nome} ha {nome.Length} lettere");
```

# Esercizio
Nella classe `Schede` completa `Scheda(string nome, int livello, double oro)` → ad esempio `"Luna lv4 - 12.50 oro"`.

# Codice
```csharp
class Schede
{
    public static string Scheda(string nome, int livello, double oro)
    {
        // scrivi qui
        return "";
    }
}
```

# Test
```csharp
eq("Luna", Schede.Scheda("Luna", 4, 12.5), "Luna lv4 - 12.50 oro");
eq("Bob", Schede.Scheda("Bob", 10, 3), "Bob lv10 - 3.00 oro");
```

# Suggerimenti
1. `$"{nome} lv{livello} - {oro:F2} oro"`
2. Se sul tuo computer esce la virgola al posto del punto, usa `oro.ToString("F2", System.Globalization.CultureInfo.InvariantCulture)`.

# Soluzione
```csharp
class Schede
{
    public static string Scheda(string nome, int livello, double oro)
    {
        return $"{nome} lv{livello} - {oro.ToString("F2", System.Globalization.CultureInfo.InvariantCulture)} oro";
    }
}
```
