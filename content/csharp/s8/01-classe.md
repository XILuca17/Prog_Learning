---
title: "Classi e oggetti"
type: code
xp: 25
---

# Spiegazione
Una **classe** è uno stampo; con `new` si creano gli **oggetti**. Il **costruttore** ha il nome della classe; `this` indica l'oggetto stesso. In C# i membri sono privati se non scrivi `public`.

```csharp
class Eroe
{
    public string Nome;
    public int Vita;

    public Eroe(string nome)
    {
        Nome = nome;
        Vita = 100;
    }
}
var ada = new Eroe("Ada");
ada.Vita -= 10;
```

# Esempio
```csharp
class Punto
{
    public int X, Y;
    public Punto(int x, int y) { X = x; Y = y; }
}
```

# Esercizio
Crea la classe `Pozione` con i campi pubblici `Nome`, `Potenza` e `Usata` (bool) e il costruttore `Pozione(string nome, int potenza)` (`Usata` parte da `false`).

# Codice
```csharp
class Pozione
{
    // scrivi qui
}
```

# Test
```csharp
var p = new Pozione("cura", 20);
eq("nome", p.Nome, "cura");
eq("potenza", p.Potenza, 20);
eq("non usata", p.Usata, false);
```

# Suggerimenti
1. Il costruttore è `public` e non ha tipo di ritorno.
2. `Nome = nome;`

# Soluzione
```csharp
class Pozione
{
    public string Nome;
    public int Potenza;
    public bool Usata;

    public Pozione(string nome, int potenza)
    {
        Nome = nome;
        Potenza = potenza;
        Usata = false;
    }
}
```
