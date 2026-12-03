---
title: "Classi astratte"
type: code
xp: 25
---

# Spiegazione
Una classe `abstract` non si può creare con `new`; i suoi metodi `abstract` non hanno corpo e le figlie **devono** scriverli con `override`:

```csharp
abstract class Forma
{
    public abstract double Area();
}
class Quadrato : Forma
{
    double lato;
    public Quadrato(double l) { lato = l; }
    public override double Area() => lato * lato;
}
```

# Esempio
```csharp
abstract class Suono
{
    public abstract string Emetti();
}
```

# Esercizio
Data la classe astratta `Forma`, crea `Cerchio` (raggio, area `3.14 * r * r`) e `Rett` (base, altezza) e la classe `Forme` con `public static double AreaTotale(List<Forma> forme)`.

# Codice
```csharp
abstract class Forma
{
    public abstract double Area();
}

// scrivi qui Cerchio, Rett e Forme
```

# Test
```csharp
eq("cerchio", new Cerchio(10).Area(), 314.0);
eq("totale", Forme.AreaTotale(new List<Forma> { new Cerchio(10), new Rett(2, 3) }), 320.0);
eq("vuoto", Forme.AreaTotale(new List<Forma>()), 0.0);
```

# Suggerimenti
1. Ogni figlia ha `public override double Area()`.
2. Nel totale: `f.Area()`.

# Soluzione
```csharp
abstract class Forma
{
    public abstract double Area();
}

class Cerchio : Forma
{
    double r;

    public Cerchio(double r)
    {
        this.r = r;
    }

    public override double Area() => 3.14 * r * r;
}

class Rett : Forma
{
    double b, h;

    public Rett(double b, double h)
    {
        this.b = b;
        this.h = h;
    }

    public override double Area() => b * h;
}

class Forme
{
    public static double AreaTotale(List<Forma> forme)
    {
        double t = 0;
        foreach (Forma f in forme) t += f.Area();
        return t;
    }
}
```
