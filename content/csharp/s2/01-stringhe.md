---
title: Stringhe e interpolazione
type: code
xp: 30
---

# Spiegazione
In C# le stringhe sono immutabili e hanno molti metodi comodi:

```csharp
string s = "  Drago Rosso ";
s.Trim()                 // "Drago Rosso"
s.ToUpper()              // "  DRAGO ROSSO "
s.Contains("Rosso")      // true
s.Split(' ', StringSplitOptions.RemoveEmptyEntries)   // ["Drago", "Rosso"]
s.Replace("o", "0")
s.Substring(2, 5)        // "Drago"
s.IndexOf("R")
string.Join("-", parti)
s.PadLeft(10, '.')       // riempie a sinistra fino a 10 caratteri
```

L'**interpolazione** con `$` inserisce valori nella stringa, anche con un formato:

```csharp
int vita = 42; double oro = 3.5;
$"Vita: {vita}, oro: {oro:F2}"      // "Vita: 42, oro: 3.50"
$"{nome,-8}|"                       // allinea a sinistra su 8 caratteri
```

Per costruire stringhe lunghe in un ciclo si usa `StringBuilder` (in `System.Text`). Le stringhe si confrontano con `==` (in C# confronta il contenuto).

# Esempio
```csharp
static string Barra(int valore, int max) {
    return "[" + new string('#', valore) + new string('.', max - valore) + "]";
}
```

# Esercizio
Nella classe statica `Testo` scrivi:

1. `string Titolo(string s)` → ogni parola con l'iniziale maiuscola e il resto minuscolo, separate da un solo spazio (`"  il  DRAGO rosso"` → `"Il Drago Rosso"`)
2. `string Scheda(string nome, int livello, double oro)` → `"Ada (lv 3) - 12.50 oro"` (oro con due decimali e il **punto**)
3. `int ContaParole(string s)`

# Codice
```csharp
static class Testo {
    // scrivi qui
}
```

# Test
```csharp
eq("titolo", Testo.Titolo("  il  DRAGO rosso"), "Il Drago Rosso");
eq("scheda", Testo.Scheda("Ada", 3, 12.5), "Ada (lv 3) - 12.50 oro");
eq("conta", Testo.ContaParole("  uno due   tre "), 3);
eq("vuota", Testo.ContaParole("   "), 0);
```

# Suggerimenti
1. `s.Split(' ', StringSplitOptions.RemoveEmptyEntries)` ignora gli spazi multipli.
2. Per ogni parola: `char.ToUpper(p[0]) + p.Substring(1).ToLower()`, poi `string.Join(" ", ...)`.
3. Per avere sempre il punto decimale: `oro.ToString("F2", System.Globalization.CultureInfo.InvariantCulture)`.

# Soluzione
```csharp
using System.Globalization;

static class Testo {
    public static string Titolo(string s) {
        var parole = s.Split(' ', StringSplitOptions.RemoveEmptyEntries);
        for (int i = 0; i < parole.Length; i++) {
            parole[i] = char.ToUpper(parole[i][0]) + parole[i].Substring(1).ToLower();
        }
        return string.Join(" ", parole);
    }

    public static string Scheda(string nome, int livello, double oro) {
        return $"{nome} (lv {livello}) - {oro.ToString("F2", CultureInfo.InvariantCulture)} oro";
    }

    public static int ContaParole(string s) {
        return s.Split(' ', StringSplitOptions.RemoveEmptyEntries).Length;
    }
}
```
