---
title: "Almeno una volta: do-while"
type: code
xp: 25
---

# Spiegazione
`do { ... } while (condizione);` esegue il blocco **almeno una volta**:

```csharp
int n = 0;
do
{
    n++;
} while (n < 3);
```

# Esempio
```csharp
int x = 10;
do
{
    Console.WriteLine("eseguito");
} while (x < 5);
```

# Esercizio
Nella classe `Cicli` completa `SommaCifre(int n)` con un `do-while` (per 0 dà 0).

# Codice
```csharp
class Cicli
{
    public static int SommaCifre(int n)
    {
        // scrivi qui
        return -1;
    }
}
```

# Test
```csharp
eq("2024", Cicli.SommaCifre(2024), 8);
eq("999", Cicli.SommaCifre(999), 27);
eq("0", Cicli.SommaCifre(0), 0);
```

# Suggerimenti
1. `s += n % 10;` poi `n /= 10;`
2. Ricorda il `;` dopo il `while`.

# Soluzione
```csharp
class Cicli
{
    public static int SommaCifre(int n)
    {
        int s = 0;
        do
        {
            s += n % 10;
            n /= 10;
        } while (n > 0);
        return s;
    }
}
```
