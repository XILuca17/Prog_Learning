---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Ogni fase richiede un ciclo diverso.

# Esempio
```csharp
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```csharp
class Torre
{
    // scrivi qui i metodi public static
}
```

# Fase 1
Nella classe `Torre` scrivi `Fattoriale(int n)` che restituisce un `long`.

# Test 1
```csharp
eq("5!", Torre.Fattoriale(5), 120L);
eq("0!", Torre.Fattoriale(0), 1L);
eq("15!", Torre.Fattoriale(15), 1307674368000L);
```

# Suggerimenti 1
1. Accumulatore `long r = 1;`
2. `for (int i = 2; i <= n; i++)`

# Fase 2
Aggiungi `Scale(int piani)`: quante scale se ognuna sale 3 piani (con `while`).

# Test 2
```csharp
eq("10 piani", Torre.Scale(10), 4);
eq("9 piani", Torre.Scale(9), 3);
eq("0", Torre.Scale(0), 0);
```

# Suggerimenti 2
1. Due contatori.
2. `while (saliti < piani)`

# Fase 3
Aggiungi `Primo(int n)` (un `bool`).

# Test 3
```csharp
eq("2", Torre.Primo(2), true);
eq("97", Torre.Primo(97), true);
eq("91", Torre.Primo(91), false);
eq("1", Torre.Primo(1), false);
```

# Suggerimenti 3
1. Minori di 2: falso.
2. Prova i divisori finché `d * d <= n`.

# Suggerimenti
1. Accumulatore `long r = 1;`
2. `for (int i = 2; i <= n; i++)`

# Soluzione
```csharp
class Torre
{
    public static long Fattoriale(int n)
    {
        long r = 1;
        for (int i = 2; i <= n; i++) r *= i;
        return r;
    }

    public static int Scale(int piani)
    {
        int saliti = 0, n = 0;
        while (saliti < piani)
        {
            saliti += 3;
            n++;
        }
        return n;
    }

    public static bool Primo(int n)
    {
        if (n < 2) return false;
        for (int d = 2; d * d <= n; d++)
        {
            if (n % d == 0) return false;
        }
        return true;
    }
}
```
