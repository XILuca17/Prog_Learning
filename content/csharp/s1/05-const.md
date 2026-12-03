---
title: "Costanti: const"
type: code
xp: 25
---

# Spiegazione
Una costante `const` non può più cambiare. Si scrive con il nome in `PascalCase`:

```csharp
class Gioco
{
    public const int VitaMassima = 100;
}
```

# Esempio
```csharp
const double Pi = 3.14159;
Console.WriteLine(2 * Pi);
```

# Esercizio
Nella classe `Tempo` dichiara `public const int SecondiOra = 3600;` e completa `Secondi(int ore, int minuti)` usandola.

# Codice
```csharp
class Tempo
{
    public static int Secondi(int ore, int minuti)
    {
        // scrivi qui
        return 0;
    }
}
```

# Test
```csharp
eq("costante", Tempo.SecondiOra, 3600);
eq("1h30", Tempo.Secondi(1, 30), 5400);
eq("0h1", Tempo.Secondi(0, 1), 60);
```

# Suggerimenti
1. `public const int SecondiOra = 3600;` dentro la classe.
2. Un minuto sono 60 secondi.

# Soluzione
```csharp
class Tempo
{
    public const int SecondiOra = 3600;

    public static int Secondi(int ore, int minuti)
    {
        return ore * SecondiOra + minuti * 60;
    }
}
```
