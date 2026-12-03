---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per metodi.

# Esempio
```csharp
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```csharp
class Alchimia
{
    // scrivi qui i metodi public static
}
```

# Fase 1
Nella classe `Alchimia` scrivi `Converti(double gradi, char verso = 'F')`: `'F'` da Celsius a Fahrenheit, `'C'` il contrario.

# Test 1
```csharp
eq("37", Alchimia.Converti(37), 98.6);
eq("212 F", Alchimia.Converti(212, 'C'), 100.0);
```

# Suggerimenti 1
1. Un parametro facoltativo.
2. Il contrario: `(gradi - 32) * 5 / 9`.

# Fase 2
Aggiungi `Media(params double[] valori)` (0 se nessuno).

# Test 2
```csharp
eq("tre", Alchimia.Media(1, 2, 6), 3.0);
eq("nessuno", Alchimia.Media(), 0.0);
```

# Suggerimenti 2
1. `valori.Length == 0`
2. Somma e dividi.

# Fase 3
Aggiungi `Mcd(int a, int b)` ricorsivo (Euclide).

# Test 3
```csharp
eq("12 e 18", Alchimia.Mcd(12, 18), 6);
eq("17 e 5", Alchimia.Mcd(17, 5), 1);
eq("con 0", Alchimia.Mcd(7, 0), 7);
```

# Suggerimenti 3
1. Caso base `b == 0`.
2. `return Mcd(b, a % b);`

# Suggerimenti
1. Un parametro facoltativo.
2. Il contrario: `(gradi - 32) * 5 / 9`.

# Soluzione
```csharp
class Alchimia
{
    public static double Converti(double gradi, char verso = 'F')
    {
        if (verso == 'F') return gradi * 9 / 5 + 32;
        return (gradi - 32) * 5 / 9;
    }

    public static double Media(params double[] valori)
    {
        if (valori.Length == 0) return 0;
        double s = 0;
        foreach (double v in valori) s += v;
        return s / valori.Length;
    }

    public static int Mcd(int a, int b)
    {
        if (b == 0) return a;
        return Mcd(b, a % b);
    }
}
```
