---
title: null e operatori sicuri
type: bug
xp: 35
---

# Spiegazione
Accedere a un membro di un riferimento `null` lancia `NullReferenceException`. C# ha operatori fatti apposta:

```csharp
string nome = null;
nome?.Length                 // null invece di un'eccezione (operatore "?.")
nome ?? "anonimo"            // "anonimo" se nome è null
nome ??= "anonimo";          // assegna solo se è null
lista?[0]                    // indicizzazione sicura
```

I tipi valore (`int`, `double`, `bool`...) non possono essere `null`, a meno di renderli **nullable** con `?`:

```csharp
int? eta = null;
eta.HasValue                 // false
eta ?? 0                     // 0
eta.GetValueOrDefault()      // 0
```

Molti metodi LINQ restituiscono `null` (o il default) quando non trovano nulla: `FirstOrDefault`, `SingleOrDefault`...

# Esempio
```csharp
int lunghezza = testo?.Length ?? 0;
```

# Esercizio
`LunghezzaNome` deve restituire la lunghezza del nome del giocatore, o 0 se il giocatore o il nome sono null. `PunteggioMigliore` deve restituire il punteggio più alto, o `null` se non ci sono punteggi. `Saluto` deve usare `"straniero"` quando il nome è null. Correggi i bug.

# Codice
```csharp
class Giocatore {
    public string Nome { get; set; }
    public List<int> Punteggi { get; set; } = new();
}

static class Controlli {
    public static int LunghezzaNome(Giocatore g) {
        return g.Nome.Length;
    }

    public static int? PunteggioMigliore(Giocatore g) {
        return g.Punteggi.Max();
    }

    public static string Saluto(Giocatore g) {
        return "Ciao " + g?.Nome ?? "straniero";
    }
}
```

# Test
```csharp
var ada = new Giocatore { Nome = "Ada", Punteggi = new List<int> { 3, 9, 4 } };
var anonimo = new Giocatore();
eq("lunghezza", Controlli.LunghezzaNome(ada), 3);
eq("nome null", Controlli.LunghezzaNome(anonimo), 0);
eq("giocatore null", Controlli.LunghezzaNome(null), 0);
eq("migliore", Controlli.PunteggioMigliore(ada), 9);
check("nessun punteggio", Controlli.PunteggioMigliore(anonimo) == null, "senza punteggi deve restituire null");
eq("saluto", Controlli.Saluto(ada), "Ciao Ada");
eq("saluto anonimo", Controlli.Saluto(anonimo), "Ciao straniero");
```

# Suggerimenti
1. `g?.Nome?.Length ?? 0` gestisce entrambi i null.
2. `Max()` su una lista vuota lancia un'eccezione: controlla `Count == 0` oppure usa `Punteggi.Select(p => (int?)p).Max()`.
3. `+` viene valutato prima di `??`: metti le parentesi `"Ciao " + (g?.Nome ?? "straniero")`.

# Soluzione
```csharp
class Giocatore {
    public string Nome { get; set; }
    public List<int> Punteggi { get; set; } = new();
}

static class Controlli {
    public static int LunghezzaNome(Giocatore g) {
        return g?.Nome?.Length ?? 0;
    }

    public static int? PunteggioMigliore(Giocatore g) {
        if (g.Punteggi.Count == 0) return null;
        return g.Punteggi.Max();
    }

    public static string Saluto(Giocatore g) {
        return "Ciao " + (g?.Nome ?? "straniero");
    }
}
```
