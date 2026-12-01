---
title: Eccezioni
type: code
xp: 35
---

# Spiegazione
Gli errori in C# si gestiscono con le **eccezioni**:

```csharp
try {
    int n = int.Parse("abc");             // FormatException
} catch (FormatException e) {
    Console.WriteLine("Formato errato: " + e.Message);
} catch (Exception e) when (e.Message.Contains("x")) {   // filtro
    ...
} finally {
    Console.WriteLine("sempre eseguito");
}
```

Si lanciano con `throw` e si possono creare eccezioni personalizzate:

```csharp
class MagiaFallita : Exception {
    public int Costo { get; }
    public MagiaFallita(string msg, int costo) : base(msg) { Costo = costo; }
}
throw new ArgumentOutOfRangeException(nameof(livello), "deve essere positivo");
```

Eccezioni comuni: `ArgumentException`, `ArgumentNullException`, `InvalidOperationException` (operazione non valida nello stato attuale), `KeyNotFoundException`, `IndexOutOfRangeException`.

In C#, a differenza di Java, non serve dichiarare quali eccezioni un metodo può lanciare. Per le risorse da chiudere si usa `using`.

# Esempio
```csharp
using var file = new StreamReader("dati.txt");   // chiuso automaticamente
```

# Esercizio
Crea l'eccezione `ManaInsufficiente` (con la proprietà `Mancante`) e la classe `Mago`:

- `Mago(int mana)` → lancia `ArgumentOutOfRangeException` se il mana è negativo
- `void Lancia(int costo)` → toglie il mana, oppure lancia `ManaInsufficiente` con messaggio `"mana insufficiente"` e `Mancante` = quanto manca
- `static int ProvaLancio(Mago m, int costo)` → lancia e restituisce il mana rimasto; se fallisce restituisce **meno** il mancante (es. -5)

# Codice
```csharp
// scrivi qui
```

# Test
```csharp
var m = new Mago(20);
m.Lancia(15);
eq("mana", m.Mana, 5);
string msg = "";
int manca = 0;
try { m.Lancia(12); } catch (ManaInsufficiente e) { msg = e.Message; manca = e.Mancante; }
eq("messaggio", msg, "mana insufficiente");
eq("mancante", manca, 7);
eq("mana intatto", m.Mana, 5);
eq("prova ok", Mago.ProvaLancio(new Mago(10), 4), 6);
eq("prova fallita", Mago.ProvaLancio(new Mago(10), 15), -5);
bool lanciata = false;
try { new Mago(-1); } catch (ArgumentOutOfRangeException) { lanciata = true; }
eq("mana negativo", lanciata, true);
```

# Suggerimenti
1. `class ManaInsufficiente : Exception { public int Mancante { get; } public ManaInsufficiente(int m) : base("mana insufficiente") { Mancante = m; } }`
2. In `Lancia`: `if (costo > Mana) throw new ManaInsufficiente(costo - Mana);`
3. `ProvaLancio` usa `try`/`catch (ManaInsufficiente e) { return -e.Mancante; }`.

# Soluzione
```csharp
class ManaInsufficiente : Exception {
    public int Mancante { get; }
    public ManaInsufficiente(int mancante) : base("mana insufficiente") {
        Mancante = mancante;
    }
}

class Mago {
    public int Mana { get; private set; }

    public Mago(int mana) {
        if (mana < 0) throw new ArgumentOutOfRangeException(nameof(mana));
        Mana = mana;
    }

    public void Lancia(int costo) {
        if (costo > Mana) throw new ManaInsufficiente(costo - Mana);
        Mana -= costo;
    }

    public static int ProvaLancio(Mago m, int costo) {
        try {
            m.Lancia(costo);
            return m.Mana;
        } catch (ManaInsufficiente e) {
            return -e.Mancante;
        }
    }
}
```
