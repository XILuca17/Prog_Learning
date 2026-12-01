---
title: "Boss: la torre degli incantesimi"
type: boss
xp: 150
---

# Spiegazione
Il Fantasma del Null si è chiuso nella torre degli incantesimi. Per raggiungerlo ti servono **proprietà, classi astratte, interfacce, eccezioni, record e pattern matching**.

# Esempio
```csharp
abstract class Incantesimo { public abstract int Costo { get; } }
```

# Esercizio
Un `Incantatore` ha mana e un libro di incantesimi. Gli incantesimi colpiscono un `Bersaglio` (record con nome, vita e scudo).

# Codice
```csharp
record Bersaglio(string Nome, int Vita, bool Scudo);

abstract class Incantesimo {
    public string Nome { get; }
    protected Incantesimo(string nome) { Nome = nome; }
    public abstract int Costo { get; }
    public abstract Bersaglio Applica(Bersaglio b);
}
```

# Fase 1
Crea `PallaDiFuoco` (costo 10, toglie 30 vita: ma se il bersaglio ha lo scudo toglie solo 10 e lo scudo **sparisce**) e `Cura` (costo 5, aggiunge 20 vita). Ogni incantesimo restituisce un **nuovo** bersaglio (usa `with`); la vita non scende sotto 0. Il nome viene dal costruttore (`new PallaDiFuoco()` si chiama "Palla di fuoco", `new Cura()` si chiama "Cura").

# Test 1
```csharp
var orco = new Bersaglio("Orco", 50, true);
var dopo = new PallaDiFuoco().Applica(orco);
eq("scudo assorbe", dopo.Vita, 40);
eq("scudo rotto", dopo.Scudo, false);
eq("originale intatto", orco.Vita, 50);
var dopo2 = new PallaDiFuoco().Applica(dopo);
eq("colpo pieno", dopo2.Vita, 10);
eq("mai sotto zero", new PallaDiFuoco().Applica(dopo2).Vita, 0);
eq("cura", new Cura().Applica(dopo2).Vita, 30);
eq("nome", new Cura().Nome, "Cura");
```

# Fase 2
Crea la classe `Incantatore` con `Mana` (proprietà con `private set`), un costruttore `Incantatore(int mana)`, il metodo `void Impara(Incantesimo i)` e `Bersaglio Lancia(string nome, Bersaglio b)`: se l'incantesimo non è nel libro lancia `KeyNotFoundException`; se il mana non basta lancia `InvalidOperationException("mana insufficiente")`; altrimenti toglie il costo e applica l'incantesimo.

# Test 2
```csharp
var mago = new Incantatore(18);
mago.Impara(new PallaDiFuoco());
mago.Impara(new Cura());
var slime = new Bersaglio("Slime", 35, false);
slime = mago.Lancia("Palla di fuoco", slime);
eq("colpito", slime.Vita, 5);
eq("mana dopo", mago.Mana, 8);
string err = "";
try { mago.Lancia("Palla di fuoco", slime); } catch (InvalidOperationException e) { err = e.Message; }
eq("mana insufficiente", err, "mana insufficiente");
bool sconosciuto = false;
try { mago.Lancia("Fulmine", slime); } catch (KeyNotFoundException) { sconosciuto = true; }
eq("incantesimo sconosciuto", sconosciuto, true);
eq("mana conservato", mago.Mana, 8);
```

# Fase 3
Aggiungi il metodo statico `Incantatore.Stato(Bersaglio b)` che usa una **switch expression con pattern**: `"sconfitto"` se la vita è 0, `"protetto"` se ha lo scudo, `"in pericolo"` se la vita è sotto 20, altrimenti `"in forma"`. E il metodo `List<string> Consiglia(Bersaglio b)`: i nomi degli incantesimi del libro che si possono pagare con il mana attuale, dal più costoso.

# Test 3
```csharp
eq("sconfitto", Incantatore.Stato(new Bersaglio("a", 0, true)), "sconfitto");
eq("protetto", Incantatore.Stato(new Bersaglio("b", 5, true)), "protetto");
eq("pericolo", Incantatore.Stato(new Bersaglio("c", 19, false)), "in pericolo");
eq("forma", Incantatore.Stato(new Bersaglio("d", 20, false)), "in forma");
var strega = new Incantatore(12);
strega.Impara(new Cura());
strega.Impara(new PallaDiFuoco());
eq("consigli", strega.Consiglia(new Bersaglio("x", 9, false)), new List<string> { "Palla di fuoco", "Cura" });
strega.Lancia("Cura", new Bersaglio("y", 1, false));
eq("consigli con poco mana", strega.Consiglia(new Bersaglio("x", 9, false)), new List<string> { "Cura" });
```

# Suggerimenti
1. `class PallaDiFuoco : Incantesimo { public PallaDiFuoco() : base("Palla di fuoco") {} public override int Costo => 10; public override Bersaglio Applica(Bersaglio b) => b.Scudo ? b with { Vita = Math.Max(0, b.Vita - 10), Scudo = false } : b with { Vita = Math.Max(0, b.Vita - 30) }; }`
2. Tieni il libro in un `Dictionary<string, Incantesimo>`; leggere una chiave mancante con `[]` lancia già `KeyNotFoundException`.
3. `b switch { { Vita: 0 } => "sconfitto", { Scudo: true } => "protetto", { Vita: < 20 } => "in pericolo", _ => "in forma" }` (l'ordine dei casi conta!). Per i consigli: `libro.Values.Where(i => i.Costo <= Mana).OrderByDescending(i => i.Costo).Select(i => i.Nome).ToList()`.

# Soluzione
```csharp
record Bersaglio(string Nome, int Vita, bool Scudo);

abstract class Incantesimo {
    public string Nome { get; }
    protected Incantesimo(string nome) { Nome = nome; }
    public abstract int Costo { get; }
    public abstract Bersaglio Applica(Bersaglio b);
}

class PallaDiFuoco : Incantesimo {
    public PallaDiFuoco() : base("Palla di fuoco") {}
    public override int Costo => 10;
    public override Bersaglio Applica(Bersaglio b) =>
        b.Scudo ? b with { Vita = Math.Max(0, b.Vita - 10), Scudo = false } : b with { Vita = Math.Max(0, b.Vita - 30) };
}

class Cura : Incantesimo {
    public Cura() : base("Cura") {}
    public override int Costo => 5;
    public override Bersaglio Applica(Bersaglio b) => b with { Vita = b.Vita + 20 };
}

class Incantatore {
    private readonly Dictionary<string, Incantesimo> libro = new();

    public int Mana { get; private set; }

    public Incantatore(int mana) { Mana = mana; }

    public void Impara(Incantesimo i) { libro[i.Nome] = i; }

    public Bersaglio Lancia(string nome, Bersaglio b) {
        var inc = libro[nome];
        if (inc.Costo > Mana) throw new InvalidOperationException("mana insufficiente");
        Mana -= inc.Costo;
        return inc.Applica(b);
    }

    public static string Stato(Bersaglio b) => b switch {
        { Vita: 0 } => "sconfitto",
        { Scudo: true } => "protetto",
        { Vita: < 20 } => "in pericolo",
        _ => "in forma"
    };

    public List<string> Consiglia(Bersaglio b) =>
        libro.Values.Where(i => i.Costo <= Mana).OrderByDescending(i => i.Costo).Select(i => i.Nome).ToList();
}
```
