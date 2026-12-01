---
title: "Boss: il torneo dei maghi"
type: boss
xp: 100
---

# Spiegazione
Al torneo dei maghi serve un tabellone dei punteggi. Userai classi, `List`, `Dictionary` e LINQ (`OrderByDescending`, `ThenBy`, `GroupBy`, `First`…).

```csharp
var punti = new Dictionary<string, int>();
punti["Ada"] = 10;
punti.TryGetValue("Bob", out int p);    // p = 0 se non c'è
var top = punti.OrderByDescending(kv => kv.Value).First().Key;
```

# Esempio
```csharp
var parole = new List<string> { "ape", "asino", "bue" };
var perLettera = parole.GroupBy(w => w[0]).ToDictionary(g => g.Key, g => g.Count());
```

# Esercizio
Crea la classe `Torneo` con:

1. `void Registra(string mago, int punti)` → aggiunge i punti al mago (se è nuovo parte da 0)
2. `int Punti(string mago)` → i punti del mago (0 se non esiste)
3. `List<string> Classifica()` → i maghi per punti **decrescenti**; a parità, in ordine alfabetico
4. `string Vincitore()` → il primo della classifica, oppure `"nessuno"` se il torneo è vuoto

# Codice
```csharp
public class Torneo {
}
```

# Fase 1
Scrivi `Registra` e `Punti`.

# Test 1
```csharp
var t1 = new Torneo();
t1.Registra("Merla", 10);
t1.Registra("Merla", 5);
eq("punti di Merla", t1.Punti("Merla"), 15);
eq("mago sconosciuto", t1.Punti("Zot"), 0);
```

# Fase 2
Scrivi `Classifica()`.

# Test 2
```csharp
var t2 = new Torneo();
t2.Registra("Merla", 15);
t2.Registra("Gandolfo", 8);
t2.Registra("Abra", 15);
eq("classifica", t2.Classifica(), new List<string> { "Abra", "Merla", "Gandolfo" });
```

# Fase 3
Scrivi `Vincitore()`.

# Test 3
```csharp
var t3 = new Torneo();
eq("vuoto", t3.Vincitore(), "nessuno");
t3.Registra("Gandolfo", 7);
t3.Registra("Abra", 15);
eq("vincitore", t3.Vincitore(), "Abra");
```

# Suggerimenti
1. Usa un `Dictionary<string, int>`; in `Registra` leggi il valore attuale con `TryGetValue` (o `GetValueOrDefault`) e aggiungi.
2. `Classifica` = `OrderByDescending(kv => kv.Value).ThenBy(kv => kv.Key).Select(kv => kv.Key).ToList()`.
3. In `Vincitore` controlla prima se il dizionario è vuoto (`Count == 0`).

# Soluzione
```csharp
public class Torneo {
    private readonly Dictionary<string, int> punti = new Dictionary<string, int>();

    public void Registra(string mago, int p) {
        punti[mago] = punti.GetValueOrDefault(mago) + p;
    }

    public int Punti(string mago) => punti.GetValueOrDefault(mago);

    public List<string> Classifica() =>
        punti.OrderByDescending(kv => kv.Value).ThenBy(kv => kv.Key, StringComparer.Ordinal).Select(kv => kv.Key).ToList();

    public string Vincitore() => punti.Count == 0 ? "nessuno" : Classifica()[0];
}
```
