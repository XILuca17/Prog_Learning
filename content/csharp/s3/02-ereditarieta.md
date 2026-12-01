---
title: Ereditarietà e interfacce
type: fill
xp: 35
---

# Spiegazione
In C# una classe eredita con `:`. I metodi da ridefinire devono essere `virtual` (o `abstract`) nella base e `override` nella sottoclasse:

```csharp
abstract class Animale {
    public string Nome { get; }
    protected Animale(string nome) { Nome = nome; }
    public abstract string Verso();               // le sottoclassi DEVONO implementarlo
    public virtual int Zampe => 4;                // le sottoclassi POSSONO ridefinirlo
    public override string ToString() => $"{Nome} fa {Verso()}";
}

class Gallina : Animale {
    public Gallina(string nome) : base(nome) {}  // base(...) chiama il costruttore del padre
    public override string Verso() => "coccodè";
    public override int Zampe => 2;
}
```

Le **interfacce** (per convenzione iniziano con `I`) descrivono capacità, e una classe può implementarne molte: `class Anatra : Animale, IVolante, INuotatore`. `sealed` impedisce di ereditare da una classe. Con `is` si controlla il tipo: `if (a is IVolante v) v.Vola();`.

# Esempio
```csharp
interface IVolante { int Quota { get; } }
```

# Esercizio
Completa la gerarchia: `Arma` è astratta, `Spada` e `Bacchetta` la estendono; la bacchetta implementa anche `IMagica`.

# Codice
```csharp
interface IMagica {
    int Mana { get; }
}

___ class Arma {
    public string Nome { get; }
    protected Arma(string nome) { Nome = nome; }
    public abstract int Danno();
    public virtual string Descrivi() => $"{Nome} ({Danno()})";
}

class Spada : Arma {
    public Spada(string nome) : ___(nome) {}
    public override int Danno() => 10;
}

class Bacchetta : Arma, IMagica {
    public Bacchetta(string nome) : base(nome) {}
    public int Mana => 30;
    public override int Danno() => 4;
    public ___ string Descrivi() => base.Descrivi() + " +" + Mana + " mana";
}

static class Armeria {
    public static int ManaTotale(List<Arma> armi) {
        int tot = 0;
        foreach (var a in armi) if (a ___ IMagica m) tot += m.Mana;
        return tot;
    }
}
```

# Test
```csharp
var armi = new List<Arma> { new Spada("Lama"), new Bacchetta("Ramo"), new Bacchetta("Stella") };
eq("spada", armi[0].Descrivi(), "Lama (10)");
eq("bacchetta", armi[1].Descrivi(), "Ramo (4) +30 mana");
eq("mana totale", Armeria.ManaTotale(armi), 60);
eq("astratta", typeof(Arma).IsAbstract, true);
```

# Suggerimenti
1. Una classe con metodi astratti deve essere `abstract`.
2. Il costruttore della classe padre si chiama con `base`.
3. Per ridefinire si usa `override`; il controllo di tipo con variabile si fa con `is`.

# Soluzione
```csharp
interface IMagica {
    int Mana { get; }
}

abstract class Arma {
    public string Nome { get; }
    protected Arma(string nome) { Nome = nome; }
    public abstract int Danno();
    public virtual string Descrivi() => $"{Nome} ({Danno()})";
}

class Spada : Arma {
    public Spada(string nome) : base(nome) {}
    public override int Danno() => 10;
}

class Bacchetta : Arma, IMagica {
    public Bacchetta(string nome) : base(nome) {}
    public int Mana => 30;
    public override int Danno() => 4;
    public override string Descrivi() => base.Descrivi() + " +" + Mana + " mana";
}

static class Armeria {
    public static int ManaTotale(List<Arma> armi) {
        int tot = 0;
        foreach (var a in armi) if (a is IMagica m) tot += m.Mana;
        return tot;
    }
}
```
