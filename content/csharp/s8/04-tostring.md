---
title: "Descrivere un oggetto: ToString"
type: code
xp: 25
---

# Spiegazione
`ToString()` dice come trasformare l'oggetto in testo: lo usano `Console.WriteLine` e l'interpolazione. Si scrive con `override` perché **ridefinisce** un metodo che tutti gli oggetti hanno.

```csharp
public override string ToString() => $"{Nome} ({Vita} PV)";
```

# Esempio
```csharp
class Oro
{
    public int N;
    public override string ToString() => N + " oro";
}
```

# Esercizio
Crea la classe `Mostro` con `Nome` e `Livello` (costruttore con entrambi) e `ToString()` che restituisce ad esempio `Slime (lv 3)`.

# Codice
```csharp
class Mostro
{
    // scrivi qui
}
```

# Test
```csharp
eq("ToString", new Mostro("Slime", 3).ToString(), "Slime (lv 3)");
eq("interpolazione", $"{new Mostro("Topo", 1)}", "Topo (lv 1)");
```

# Suggerimenti
1. `public override string ToString()`
2. Deve essere `public override`.

# Soluzione
```csharp
class Mostro
{
    public string Nome;
    public int Livello;

    public Mostro(string nome, int livello)
    {
        Nome = nome;
        Livello = livello;
    }

    public override string ToString() => $"{Nome} (lv {Livello})";
}
```
