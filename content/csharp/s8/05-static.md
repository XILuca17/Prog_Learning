---
title: "Membri static"
type: code
xp: 25
---

# Spiegazione
Un campo `static` appartiene alla **classe**, non al singolo oggetto: è condiviso da tutti. Utile per contatori e numeri progressivi:

```csharp
class Mostro
{
    public static int Creati = 0;
    public Mostro() { Creati++; }
}
```

# Esempio
```csharp
class Punti
{
    public static int Totale = 0;
    public static void Aggiungi(int n) => Totale += n;
}
```

# Esercizio
Crea la classe `Biglietto` con il campo `static int prossimo = 100` (privato), la proprietà `Numero { get; }` e un costruttore senza parametri che assegna a ogni biglietto il numero successivo (100, 101, 102…).

# Codice
```csharp
class Biglietto
{
    // scrivi qui
}
```

# Test
```csharp
var a = new Biglietto();
var b = new Biglietto();
var c = new Biglietto();
eq("primo", a.Numero, 100);
eq("terzo", c.Numero, 102);
```

# Suggerimenti
1. `static int prossimo = 100;`
2. Nel costruttore: `Numero = prossimo++;`

# Soluzione
```csharp
class Biglietto
{
    static int prossimo = 100;

    public int Numero { get; }

    public Biglietto()
    {
        Numero = prossimo++;
    }
}
```
