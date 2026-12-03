---
title: "Boss: lo zoo polimorfico"
type: boss
xp: 120
---

# Spiegazione
Nello zoo ogni animale fa a modo suo.

# Esempio
```csharp
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```csharp
// scrivi qui le classi
```

# Fase 1
Crea la classe astratta `Animale` (campo `Nome`, costruttore, `abstract string Verso()`, `string Presentati()` → `"NOME fa VERSO"`) e le figlie `Gatto` (`"miao"`) e `Cane` (`"bau"`).

# Test 1
```csharp
eq("gatto", new Gatto("Micio").Presentati(), "Micio fa miao");
Animale a = new Cane("Fido");
eq("cane", a.Verso(), "bau");
```

# Suggerimenti 1
1. Le figlie chiamano `: base(nome)`.
2. `Presentati` usa `Verso()`.

# Fase 2
Crea l'eccezione `AnimaleSconosciuto` (estende `Exception`) e la classe `Zoo` con `public static Animale Crea(string tipo, string nome)`: `"gatto"` o `"cane"`, altrimenti lancia `AnimaleSconosciuto`.

# Test 2
```csharp
eq("crea", Zoo.Crea("gatto", "Tom").Presentati(), "Tom fa miao");
bool preso = false;
try
{
    Zoo.Crea("pesce", "Nemo");
}
catch (AnimaleSconosciuto)
{
    preso = true;
}
check("sconosciuto", preso, "per un tipo sconosciuto serve AnimaleSconosciuto");
```

# Suggerimenti 2
1. Un `switch` con `_ => throw new AnimaleSconosciuto(...)`.
2. Il costruttore dell'eccezione chiama `: base(msg)`.

# Fase 3
Aggiungi a `Zoo` `public static List<Animale> CreaTutti(List<string> tipi)`: crea gli animali (nomi `"A1"`, `"A2"`…, numerati solo quelli validi) saltando i tipi sconosciuti.

# Test 3
```csharp
var z = Zoo.CreaTutti(new List<string> { "gatto", "pesce", "cane" });
eq("quanti", z.Count, 2);
eq("secondo", z[1].Presentati(), "A2 fa bau");
```

# Suggerimenti 3
1. Un `try`/`catch` dentro il ciclo.
2. Il nome usa `r.Count + 1`.

# Suggerimenti
1. Le figlie chiamano `: base(nome)`.
2. `Presentati` usa `Verso()`.

# Soluzione
```csharp
abstract class Animale
{
    public string Nome;

    public Animale(string nome)
    {
        Nome = nome;
    }

    public abstract string Verso();

    public string Presentati() => $"{Nome} fa {Verso()}";
}

class Gatto : Animale
{
    public Gatto(string nome) : base(nome) { }
    public override string Verso() => "miao";
}

class Cane : Animale
{
    public Cane(string nome) : base(nome) { }
    public override string Verso() => "bau";
}

class AnimaleSconosciuto : Exception
{
    public AnimaleSconosciuto(string msg) : base(msg) { }
}

class Zoo
{
    public static Animale Crea(string tipo, string nome)
    {
        return tipo switch
        {
            "gatto" => new Gatto(nome),
            "cane" => new Cane(nome),
            _ => throw new AnimaleSconosciuto(tipo),
        };
    }

    public static List<Animale> CreaTutti(List<string> tipi)
    {
        var r = new List<Animale>();
        foreach (string t in tipi)
        {
            try
            {
                r.Add(Crea(t, "A" + (r.Count + 1)));
            }
            catch (AnimaleSconosciuto)
            {
                // saltato
            }
        }
        return r;
    }
}
```
