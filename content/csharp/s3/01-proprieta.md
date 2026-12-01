---
title: Proprietà e incapsulamento
type: code
xp: 30
---

# Spiegazione
In C# i campi si espongono tramite **proprietà**, che sembrano variabili ma possono contenere logica:

```csharp
class Eroe {
    public string Nome { get; }                  // solo lettura (si assegna nel costruttore)
    public int Livello { get; private set; } = 1; // leggibile da fuori, modificabile solo dentro
    private int vita = 100;
    public int Vita {                             // proprietà con logica
        get => vita;
        set => vita = Math.Clamp(value, 0, 100);  // value è il valore assegnato
    }
    public bool Vivo => Vita > 0;                 // calcolata
    public Eroe(string nome) { Nome = nome; }
}

var e = new Eroe("Ada") { Vita = 150 };   // inizializzatore di oggetto: Vita diventa 100
```

`init` al posto di `set` permette di assegnare la proprietà solo durante la creazione dell'oggetto.

# Esempio
```csharp
class Temperatura {
    public double Celsius { get; set; }
    public double Fahrenheit => Celsius * 9 / 5 + 32;
}
```

# Esercizio
Crea la classe `Batteria`:

- costruttore `Batteria(int capacita)`; la proprietà `Capacita` è di sola lettura
- `Carica` (int): impostandola, il valore resta tra 0 e `Capacita`; parte da 0
- `Percentuale` (int, calcolata): carica × 100 / capacità
- `Scarica` (bool, calcolata): vera se la carica è 0
- metodo `void Usa(int quanto)` che toglie carica

# Codice
```csharp
// scrivi qui
```

# Test
```csharp
var b = new Batteria(200);
eq("vuota", b.Scarica, true);
b.Carica = 500;
eq("limitata", b.Carica, 200);
b.Usa(50);
eq("percentuale", b.Percentuale, 75);
b.Usa(1000);
eq("mai sotto zero", b.Carica, 0);
eq("capacità", b.Capacita, 200);
var p = typeof(Batteria).GetProperty("Capacita");
eq("capacità in sola lettura", p.CanWrite, false);
```

# Suggerimenti
1. `public int Capacita { get; }` si assegna nel costruttore.
2. Per `Carica` serve un campo privato e `set => carica = Math.Clamp(value, 0, Capacita);`
3. `Usa` può semplicemente fare `Carica -= quanto;` (il setter limita il valore).

# Soluzione
```csharp
class Batteria {
    private int carica;

    public Batteria(int capacita) {
        Capacita = capacita;
    }

    public int Capacita { get; }

    public int Carica {
        get => carica;
        set => carica = Math.Clamp(value, 0, Capacita);
    }

    public int Percentuale => Carica * 100 / Capacita;

    public bool Scarica => Carica == 0;

    public void Usa(int quanto) {
        Carica -= quanto;
    }
}
```
