---
title: Classi e proprietà
type: order
xp: 30
---

# Spiegazione
In C# le classi hanno **proprietà**, che si comportano come variabili ma possono controllare l'accesso:

```csharp
public class Eroe {
    public string Nome { get; }          // si può solo leggere
    public int Vite { get; private set; } // si legge da fuori, si cambia solo da dentro

    public Eroe(string nome) {           // costruttore
        Nome = nome;
        Vite = 3;
    }

    public void Colpito() => Vite--;
}
```

# Esempio
```csharp
var e = new Eroe("Ada");
e.Colpito();
Console.WriteLine($"{e.Nome}: {e.Vite} vite");
```

# Esercizio
Riordina le righe della classe `Borraccia`: ha una capacità fissa, una quantità d'acqua che parte da 0, `Riempi()` la porta alla capacità e `Bevi(int sorsi)` toglie acqua senza scendere sotto zero.

# Codice
```csharp
public class Borraccia {
    public int Capacita { get; }
    public int Acqua { get; private set; }
    public Borraccia(int capacita) {
        Capacita = capacita;
    }
    public void Riempi() => Acqua = Capacita;
    public void Bevi(int sorsi) => Acqua = Math.Max(0, Acqua - sorsi);
}
```

# Test
```csharp
var b = new Borraccia(10);
eq("parte vuota", b.Acqua, 0);
b.Riempi();
eq("piena", b.Acqua, 10);
b.Bevi(3);
eq("dopo 3 sorsi", b.Acqua, 7);
b.Bevi(50);
eq("non sotto zero", b.Acqua, 0);
```

# Suggerimenti
1. Dopo la riga della classe vengono le due proprietà.
2. Il costruttore occupa tre righe: firma, assegnazione, `}`.
3. I due metodi brevi con `=>` stanno su una riga ciascuno, prima della `}` finale.

# Soluzione
```csharp
public class Borraccia {
    public int Capacita { get; }
    public int Acqua { get; private set; }
    public Borraccia(int capacita) {
        Capacita = capacita;
    }
    public void Riempi() => Acqua = Capacita;
    public void Bevi(int sorsi) => Acqua = Math.Max(0, Acqua - sorsi);
}
```
