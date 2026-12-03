---
title: "Scrivere un metodo"
type: code
xp: 25
---

# Spiegazione
Un metodo dichiara il tipo del risultato (`void` se non restituisce niente), il nome e i parametri. Perché si possa usare da fuori dalla classe deve essere `public`:

```csharp
public static int Area(int b, int h)
{
    return b * h;
}
```

Per i metodi di una riga c'è anche la forma breve: `public static int Doppio(int n) => n * 2;`

# Esempio
```csharp
static int Doppio(int n) => n * 2;
```

# Esercizio
Nella classe `Geo` scrivi `public static int Perimetro(int b, int h)`.

# Codice
```csharp
class Geo
{
    // scrivi qui il metodo Perimetro
}
```

# Test
```csharp
eq("3x4", Geo.Perimetro(3, 4), 14);
eq("1x1", Geo.Perimetro(1, 1), 4);
```

# Suggerimenti
1. `public static int Perimetro(int b, int h) { ... }`
2. `return 2 * (b + h);`

# Soluzione
```csharp
class Geo
{
    public static int Perimetro(int b, int h)
    {
        return 2 * (b + h);
    }
}
```
