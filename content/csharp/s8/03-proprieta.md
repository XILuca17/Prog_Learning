---
title: "Proprietà"
type: code
xp: 25
---

# Spiegazione
Le **proprietà** sono il modo C# di esporre i dati: da fuori sembrano campi, ma puoi decidere chi può leggerli e scriverli.

```csharp
class Conto
{
    public int Saldo { get; private set; }   // tutti leggono, solo la classe scrive
    public bool Preleva(int x)
    {
        if (x > Saldo) return false;
        Saldo -= x;
        return true;
    }
}
```

# Esempio
```csharp
class Moneta
{
    public int Valore { get; }
    public Moneta(int v) { Valore = v; }
}
```

# Esercizio
Crea la classe `Eroe` con la proprietà `Nome { get; }`, la proprietà `Vita { get; private set; }` (parte da 100), il costruttore `Eroe(string nome)` e i metodi `Colpito(int danno)` (minimo 0) e `Cura(int n)` (massimo 100).

# Codice
```csharp
class Eroe
{
    // scrivi qui
}
```

# Test
```csharp
var e = new Eroe("Ada");
eq("nome", e.Nome, "Ada");
e.Colpito(30);
eq("colpo", e.Vita, 70);
e.Cura(50);
eq("massimo 100", e.Vita, 100);
e.Colpito(500);
eq("minimo 0", e.Vita, 0);
```

# Suggerimenti
1. `Math.Max` e `Math.Min` tengono i limiti.
2. `public int Vita { get; private set; } = 100;`

# Soluzione
```csharp
class Eroe
{
    public string Nome { get; }
    public int Vita { get; private set; } = 100;

    public Eroe(string nome)
    {
        Nome = nome;
    }

    public void Colpito(int danno)
    {
        Vita = Math.Max(Vita - danno, 0);
    }

    public void Cura(int n)
    {
        Vita = Math.Min(Vita + n, 100);
    }
}
```
