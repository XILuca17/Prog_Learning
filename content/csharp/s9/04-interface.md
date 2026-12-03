---
title: "Interfacce"
type: code
xp: 25
---

# Spiegazione
Un'**interfaccia** elenca dei membri che una classe promette di avere. Per convenzione il nome inizia con `I`. Una classe può implementarne **più** di una.

```csharp
interface IVolante
{
    string Vola();
}
class Drago : IVolante
{
    public string Vola() => "il drago vola";
}
```

# Esempio
```csharp
interface ISaluto { string Ciao(); }
class Gatto : ISaluto { public string Ciao() => "miao"; }
```

# Esercizio
Crea l'interfaccia `IIncantesimo` con `int Costo()` e `string Nome()`, le classi `Fuoco` (costo 5, nome `"fuoco"`) e `Gelo` (costo 3, `"gelo"`), e la classe `Grimorio` con `public static int CostoTotale(List<IIncantesimo> v)`.

# Codice
```csharp
// scrivi qui l'interfaccia, le classi e Grimorio
```

# Test
```csharp
IIncantesimo i = new Fuoco();
eq("fuoco", i.Costo(), 5);
eq("gelo nome", new Gelo().Nome(), "gelo");
eq("totale", Grimorio.CostoTotale(new List<IIncantesimo> { new Fuoco(), new Gelo(), new Gelo() }), 11);
```

# Suggerimenti
1. `class Fuoco : IIncantesimo`
2. I metodi implementati sono `public`.

# Soluzione
```csharp
interface IIncantesimo
{
    int Costo();
    string Nome();
}

class Fuoco : IIncantesimo
{
    public int Costo() => 5;
    public string Nome() => "fuoco";
}

class Gelo : IIncantesimo
{
    public int Costo() => 3;
    public string Nome() => "gelo";
}

class Grimorio
{
    public static int CostoTotale(List<IIncantesimo> v)
    {
        int t = 0;
        foreach (IIncantesimo i in v) t += i.Costo();
        return t;
    }
}
```
