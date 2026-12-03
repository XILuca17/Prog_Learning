---
title: "Ridefinire: virtual e override"
type: code
xp: 25
---

# Spiegazione
In C# un metodo si può ridefinire solo se la madre lo dichiara `virtual`; la figlia usa `override`. Una variabile del tipo della madre può contenere una figlia, e viene chiamata la versione giusta (**polimorfismo**):

```csharp
class Animale { public virtual string Verso() => "..."; }
class Gatto : Animale { public override string Verso() => "miao"; }
Animale a = new Gatto();
a.Verso();   // "miao"
```

# Esempio
```csharp
class A { public virtual int F() => 1; }
class B : A { public override int F() => 2; }
```

# Esercizio
Data la classe `Nemico`, crea `Drago` (danno 10, nome `"drago"`) e `Slime` (danno 1, nome `"slime"`), e la classe `Ondata` con `public static int DannoTotale(List<Nemico> v)`.

# Codice
```csharp
class Nemico
{
    public virtual int Danno() => 1;
    public virtual string Nome() => "nemico";
}

// scrivi qui Drago, Slime e Ondata
```

# Test
```csharp
Nemico d = new Drago();
eq("drago", d.Danno(), 10);
eq("slime nome", new Slime().Nome(), "slime");
eq("slime danno", new Slime().Danno(), 1);
eq("totale", Ondata.DannoTotale(new List<Nemico> { new Drago(), new Slime(), new Drago() }), 21);
```

# Suggerimenti
1. `class Drago : Nemico` con `public override int Danno()`.
2. Nel totale chiami `n.Danno()` senza sapere che nemico è.

# Soluzione
```csharp
class Nemico
{
    public virtual int Danno() => 1;
    public virtual string Nome() => "nemico";
}

class Drago : Nemico
{
    public override int Danno() => 10;
    public override string Nome() => "drago";
}

class Slime : Nemico
{
    public override string Nome() => "slime";
}

class Ondata
{
    public static int DannoTotale(List<Nemico> v)
    {
        int t = 0;
        foreach (Nemico n in v) t += n.Danno();
        return t;
    }
}
```
