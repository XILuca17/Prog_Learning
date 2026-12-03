---
title: "Accumulare un risultato"
type: code
xp: 25
---

# Spiegazione
```csharp
int totale = 0;
for (int i = 1; i <= 3; i++) totale += i;   // 6
```

# Esempio
```csharp
long p = 1;
for (int i = 1; i <= 10; i++) p *= i;
Console.WriteLine(p);
```

# Esercizio
Nella classe `Cicli` completa `SommaPari(int n)`: la somma dei pari da 2 a n.

# Codice
```csharp
class Cicli
{
    public static int SommaPari(int n)
    {
        // scrivi qui
        return -1;
    }
}
```

# Test
```csharp
eq("fino a 10", Cicli.SommaPari(10), 30);
eq("fino a 7", Cicli.SommaPari(7), 12);
eq("fino a 1", Cicli.SommaPari(1), 0);
```

# Suggerimenti
1. Parti da `totale = 0` e da `i = 2`.
2. Il passo è `i += 2`.

# Soluzione
```csharp
class Cicli
{
    public static int SommaPari(int n)
    {
        int totale = 0;
        for (int i = 2; i <= n; i += 2) totale += i;
        return totale;
    }
}
```
