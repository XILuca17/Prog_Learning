---
title: "Boss: l'arena degli oggetti"
type: boss
xp: 120
---

# Spiegazione
Nell'arena combattono oggetti.

# Esempio
```csharp
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```csharp
class Combattente
{
    // scrivi qui
}
```

# Fase 1
Crea la classe `Combattente` con le proprietà `Nome { get; }`, `Vita { get; private set; }`, `Forza { get; }`, il costruttore con i tre valori e i metodi `Vivo()` e `Subisci(int d)` (vita minima 0).

# Test 1
```csharp
var c = new Combattente("A", 30, 10);
c.Subisci(12);
eq("vita", c.Vita, 18);
c.Subisci(100);
eq("minimo 0", c.Vita, 0);
eq("sconfitto", c.Vivo(), false);
```

# Suggerimenti 1
1. Tutto `public`, metodi senza `static`.
2. `Vita = Math.Max(Vita - d, 0);`

# Fase 2
Aggiungi `Colpisci(Combattente altro)` e `ToString()` → `"A: 30 PV"`.

# Test 2
```csharp
var a = new Combattente("A", 30, 10);
var b = new Combattente("B", 15, 4);
a.Colpisci(b);
eq("colpo", b.Vita, 5);
eq("ToString", a.ToString(), "A: 30 PV");
```

# Suggerimenti 2
1. `altro.Subisci(Forza);`
2. Ricorda `public override`.

# Fase 3
Crea la classe `Arena` con `public static string Duello(Combattente a, Combattente b)`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore.

# Test 3
```csharp
eq("duello", Arena.Duello(new Combattente("Ada", 20, 8), new Combattente("Bob", 30, 5)), "Ada");
```

# Suggerimenti 3
1. `while (a.Vivo() && b.Vivo())`
2. b risponde solo se è vivo.

# Suggerimenti
1. Tutto `public`, metodi senza `static`.
2. `Vita = Math.Max(Vita - d, 0);`

# Soluzione
```csharp
class Combattente
{
    public string Nome { get; }
    public int Vita { get; private set; }
    public int Forza { get; }

    public Combattente(string nome, int vita, int forza)
    {
        Nome = nome;
        Vita = vita;
        Forza = forza;
    }

    public bool Vivo() => Vita > 0;

    public void Subisci(int d)
    {
        Vita = Math.Max(Vita - d, 0);
    }

    public void Colpisci(Combattente altro)
    {
        altro.Subisci(Forza);
    }

    public override string ToString() => $"{Nome}: {Vita} PV";
}

class Arena
{
    public static string Duello(Combattente a, Combattente b)
    {
        while (a.Vivo() && b.Vivo())
        {
            a.Colpisci(b);
            if (b.Vivo()) b.Colpisci(a);
        }
        return a.Vivo() ? a.Nome : b.Nome;
    }
}
```
