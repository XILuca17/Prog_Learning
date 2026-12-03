---
title: "Metodi degli oggetti"
type: code
xp: 25
---

# Spiegazione
I metodi **senza** `static` lavorano sull'oggetto e ne usano i campi:

```csharp
class Rettangolo
{
    public int Base, Altezza;
    public Rettangolo(int b, int h) { Base = b; Altezza = h; }
    public int Area() => Base * Altezza;
}
new Rettangolo(3, 4).Area()   // 12
```

# Esempio
```csharp
class Contatore
{
    public int N;
    public void Incrementa() => N++;
}
```

# Esercizio
Crea la classe `Rettangolo` (costruttore con base e altezza) con i metodi `Area()`, `Perimetro()` e `Quadrato()`.

# Codice
```csharp
class Rettangolo
{
    // scrivi qui
}
```

# Test
```csharp
var r = new Rettangolo(3, 4);
eq("area", r.Area(), 12);
eq("perimetro", r.Perimetro(), 14);
eq("non quadrato", r.Quadrato(), false);
eq("quadrato", new Rettangolo(2, 2).Quadrato(), true);
```

# Suggerimenti
1. Niente `static` nei metodi, ma `public` sì.
2. Usano direttamente `Base` e `Altezza`.

# Soluzione
```csharp
class Rettangolo
{
    public int Base, Altezza;

    public Rettangolo(int b, int h)
    {
        Base = b;
        Altezza = h;
    }

    public int Area() => Base * Altezza;

    public int Perimetro() => 2 * (Base + Altezza);

    public bool Quadrato() => Base == Altezza;
}
```
