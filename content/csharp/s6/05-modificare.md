---
title: "Modificare una lista"
type: code
xp: 25
---

# Spiegazione
```csharp
lista.Insert(0, x);     // inserisce in testa
lista.RemoveAt(0);      // toglie il primo (per posizione)
lista[1] = y;           // sostituisce
lista.IndexOf(x)        // posizione o -1
```

# Esempio
```csharp
var c = new List<string> { "Ada", "Bob" };
c.Insert(0, "Zoe");
Console.WriteLine(string.Join(", ", c));
```

# Esercizio
Nella classe `Liste` completa `Turno(List<string> coda, string nuovo)`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce.

# Codice
```csharp
class Liste
{
    public static string Turno(List<string> coda, string nuovo)
    {
        // scrivi qui
        return "";
    }
}
```

# Test
```csharp
var c = new List<string> { "Ada", "Bob" };
eq("esce il primo", Liste.Turno(c, "Cid"), "Ada");
eq("coda", c, new[] { "Bob", "Cid" });
```

# Suggerimenti
1. `coda.Add(nuovo);`
2. Salva `coda[0]` prima di `RemoveAt(0)`.

# Soluzione
```csharp
class Liste
{
    public static string Turno(List<string> coda, string nuovo)
    {
        coda.Add(nuovo);
        string primo = coda[0];
        coda.RemoveAt(0);
        return primo;
    }
}
```
