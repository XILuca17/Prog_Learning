---
title: "Lanciare le tue eccezioni"
type: code
xp: 25
---

# Spiegazione
Con `throw` si lancia un'eccezione. Le tue eccezioni sono classi che estendono `Exception`:

```csharp
class ManaFinito : Exception
{
    public ManaFinito(string msg) : base(msg) { }
}

if (costo > mana) throw new ManaFinito("mana insufficiente");
```

# Esempio
```csharp
try
{
    throw new ArgumentException("età negativa");
}
catch (ArgumentException e)
{
    Console.WriteLine(e.Message);
}
```

# Esercizio
Crea l'eccezione `SaldoInsufficiente` (estende `Exception`, con un costruttore che riceve il messaggio) e la classe `Banca` con `public static int Preleva(int saldo, int importo)`: il nuovo saldo, oppure lancia `SaldoInsufficiente("saldo insufficiente")`.

# Codice
```csharp
// scrivi qui l'eccezione e la classe Banca
```

# Test
```csharp
eq("prelievo", Banca.Preleva(100, 30), 70);
string msg = null;
try
{
    Banca.Preleva(10, 50);
}
catch (SaldoInsufficiente e)
{
    msg = e.Message;
}
eq("errore", msg, "saldo insufficiente");
```

# Suggerimenti
1. `class SaldoInsufficiente : Exception { public SaldoInsufficiente(string msg) : base(msg) { } }`
2. `throw new SaldoInsufficiente("saldo insufficiente");`

# Soluzione
```csharp
class SaldoInsufficiente : Exception
{
    public SaldoInsufficiente(string msg) : base(msg) { }
}

class Banca
{
    public static int Preleva(int saldo, int importo)
    {
        if (importo > saldo) throw new SaldoInsufficiente("saldo insufficiente");
        return saldo - importo;
    }
}
```
