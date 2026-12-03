---
title: "Ereditarietà"
type: code
xp: 25
---

# Spiegazione
Con `: Madre` una classe eredita campi e metodi; `: base(...)` chiama il costruttore della madre:

```csharp
class Personaggio
{
    public string Nome;
    public Personaggio(string nome) { Nome = nome; }
    public string Saluta() => "Ciao, sono " + Nome;
}

class Mago : Personaggio
{
    public int Mana = 50;
    public Mago(string nome) : base(nome) { }
}
```

# Esempio
```csharp
class Animale { public int Zampe = 4; }
class Gatto : Animale { public bool Fusa = true; }
```

# Esercizio
Data la classe `Personaggio`, crea `Mago` con il campo `Mana` (parte da 50) e il metodo `bool Incanta(int costo)`.

# Codice
```csharp
class Personaggio
{
    public string Nome;

    public Personaggio(string nome)
    {
        Nome = nome;
    }

    public string Saluta() => "Ciao, sono " + Nome;
}

// scrivi qui la classe Mago
```

# Test
```csharp
var m = new Mago("Merlo");
eq("Saluta ereditato", m.Saluta(), "Ciao, sono Merlo");
eq("incanta", m.Incanta(20), true);
eq("mana", m.Mana, 30);
eq("non basta", m.Incanta(40), false);
check("è un Personaggio", m is Personaggio);
```

# Suggerimenti
1. `class Mago : Personaggio`
2. Il costruttore: `public Mago(string nome) : base(nome) { }`

# Soluzione
```csharp
class Personaggio
{
    public string Nome;

    public Personaggio(string nome)
    {
        Nome = nome;
    }

    public string Saluta() => "Ciao, sono " + Nome;
}

class Mago : Personaggio
{
    public int Mana = 50;

    public Mago(string nome) : base(nome) { }

    public bool Incanta(int costo)
    {
        if (costo > Mana) return false;
        Mana -= costo;
        return true;
    }
}
```
