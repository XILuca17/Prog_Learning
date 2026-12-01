---
title: Dictionary e HashSet
type: fill
xp: 35
---

# Spiegazione
`Dictionary<K, V>` associa chiavi e valori:

```csharp
var punti = new Dictionary<string, int>();
punti["Ada"] = 10;                       // inserisce o modifica
punti.Add("Bob", 5);                     // Add lancia un'eccezione se la chiave c'è già
punti.ContainsKey("Zoe");                // false
if (punti.TryGetValue("Ada", out int p)) { ... }   // lettura sicura
punti.GetValueOrDefault("Zoe", 0);
foreach (var (nome, valore) in punti) { ... }       // decostruzione
punti.Remove("Bob");
```

Leggere `punti["Zoe"]` con una chiave mancante lancia `KeyNotFoundException`: usa `TryGetValue`.

`HashSet<T>` contiene valori senza doppioni (`Add` restituisce `false` se c'era già), `SortedDictionary` e `SortedSet` tengono le chiavi in ordine.

# Esempio
```csharp
var lettere = new SortedDictionary<char, int>();
foreach (char c in "banana") lettere[c] = lettere.GetValueOrDefault(c) + 1;
```

# Esercizio
Completa la classe `Rubrica`: `Aggiungi` restituisce `false` se il nome c'è già; `Numero` restituisce il numero o `"sconosciuto"`; `Prefissi` restituisce i prefissi distinti (le prime 3 cifre) in ordine.

# Codice
```csharp
class Rubrica {
    private readonly Dictionary<string, string> numeri = new();

    public bool Aggiungi(string nome, string numero) {
        if (numeri.___(nome)) return false;
        numeri[nome] = numero;
        return true;
    }

    public string Numero(string nome) {
        return numeri.___(nome, out var n) ? n : "sconosciuto";
    }

    public List<string> Prefissi() {
        var set = new ___<string>();
        foreach (var n in numeri.Values) set.Add(n.Substring(0, 3));
        return set.ToList();
    }
}
```

# Test
```csharp
var r = new Rubrica();
eq("aggiunge", r.Aggiungi("Ada", "333111"), true);
r.Aggiungi("Bob", "347222");
r.Aggiungi("Cid", "333999");
eq("doppione", r.Aggiungi("Ada", "000"), false);
eq("numero", r.Numero("Bob"), "347222");
eq("non cambiato", r.Numero("Ada"), "333111");
eq("sconosciuto", r.Numero("Zoe"), "sconosciuto");
eq("prefissi", r.Prefissi(), new List<string> { "333", "347" });
```

# Suggerimenti
1. Per sapere se una chiave esiste: `ContainsKey`.
2. La lettura sicura con `out` è `TryGetValue`.
3. Un insieme **ordinato** senza doppioni è `SortedSet`.

# Soluzione
```csharp
class Rubrica {
    private readonly Dictionary<string, string> numeri = new();

    public bool Aggiungi(string nome, string numero) {
        if (numeri.ContainsKey(nome)) return false;
        numeri[nome] = numero;
        return true;
    }

    public string Numero(string nome) {
        return numeri.TryGetValue(nome, out var n) ? n : "sconosciuto";
    }

    public List<string> Prefissi() {
        var set = new SortedSet<string>();
        foreach (var n in numeri.Values) set.Add(n.Substring(0, 3));
        return set.ToList();
    }
}
```
