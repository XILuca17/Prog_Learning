---
title: "Valori che mancano: null"
type: code
xp: 25
---

# Spiegazione
`null` vuol dire "nessun valore". C# ha operatori comodi per gestirlo:

```csharp
string nome = null;
nome ?? "anonimo"        // "anonimo": il valore di riserva
nome?.Length             // null invece di un errore
int? n = null;           // un int che può mancare
n ?? 0                   // 0
parole.FirstOrDefault(p => p.StartsWith("z"))   // null se nessuna
```

# Esempio
```csharp
string s = null;
Console.WriteLine(s?.Length ?? -1);
```

# Esercizio
Nella classe `Ricerca` completa `PrimoLungo(List<string> v, int min)`: la prima parola lunga almeno `min`, oppure `"nessuna"` (usa `FirstOrDefault` e `??`), e `Lunghezza(string s)`: la lunghezza oppure 0 se `s` è `null` (usa `?.` e `??`).

# Codice
```csharp
class Ricerca
{
    public static string PrimoLungo(List<string> v, int min)
    {
        // scrivi qui
        return v[0];
    }

    public static int Lunghezza(string s)
    {
        // scrivi qui
        return s.Length;
    }
}
```

# Test
```csharp
eq("trovata", Ricerca.PrimoLungo(new List<string> { "re", "drago", "elfo" }, 4), "drago");
eq("nessuna", Ricerca.PrimoLungo(new List<string> { "re" }, 4), "nessuna");
eq("testo", Ricerca.Lunghezza("pixel"), 5);
eq("null", Ricerca.Lunghezza(null), 0);
```

# Suggerimenti
1. `v.FirstOrDefault(p => p.Length >= min) ?? "nessuna"`
2. `s?.Length ?? 0`

# Soluzione
```csharp
class Ricerca
{
    public static string PrimoLungo(List<string> v, int min)
    {
        return v.FirstOrDefault(p => p.Length >= min) ?? "nessuna";
    }

    public static int Lunghezza(string s)
    {
        return s?.Length ?? 0;
    }
}
```
