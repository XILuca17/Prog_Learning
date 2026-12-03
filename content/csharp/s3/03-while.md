---
title: "Finché è vero: while"
type: code
xp: 25
---

# Spiegazione
```csharp
int n = 1;
while (n < 100) n *= 2;
```

# Esempio
```csharp
int vite = 3;
while (vite > 0)
{
    Console.WriteLine(vite);
    vite--;
}
```

# Esercizio
Nella classe `Cicli` completa `AnniPerRaddoppio(double soldi)`: ogni anno +10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?

# Codice
```csharp
class Cicli
{
    public static int AnniPerRaddoppio(double soldi)
    {
        // scrivi qui
        return 0;
    }
}
```

# Test
```csharp
eq("da 100", Cicli.AnniPerRaddoppio(100), 8);
eq("da 1", Cicli.AnniPerRaddoppio(1), 8);
```

# Suggerimenti
1. Salva l'obiettivo prima del ciclo.
2. `while (soldi < obiettivo)`

# Soluzione
```csharp
class Cicli
{
    public static int AnniPerRaddoppio(double soldi)
    {
        double obiettivo = soldi * 2;
        int anni = 0;
        while (soldi < obiettivo)
        {
            soldi *= 1.1;
            anni++;
        }
        return anni;
    }
}
```
