---
title: "Stesso nome, parametri diversi"
type: code
xp: 25
---

# Spiegazione
Più metodi possono avere lo **stesso nome** se i parametri sono diversi (*overloading*):

```csharp
public static int Doppio(int x) => x * 2;
public static string Doppio(string s) => s + s;
```

# Esempio
```csharp
static double Area(double r) => 3.14 * r * r;
static double Area(double b, double h) => b * h;
```

# Esercizio
Nella classe `Descr` scrivi tre metodi `Descrivi`: con un `int` → `"intero 5"`, con un `double` → `"decimale"`, con un `bool` → `"vero"` o `"falso"`.

# Codice
```csharp
class Descr
{
    // scrivi qui i tre metodi Descrivi
}
```

# Test
```csharp
eq("int", Descr.Descrivi(5), "intero 5");
eq("double", Descr.Descrivi(2.5), "decimale");
eq("bool", Descr.Descrivi(true), "vero");
eq("falso", Descr.Descrivi(false), "falso");
```

# Suggerimenti
1. Tre metodi con lo stesso nome.
2. Il tipo del parametro li distingue.

# Soluzione
```csharp
class Descr
{
    public static string Descrivi(int n) => "intero " + n;

    public static string Descrivi(double d) => "decimale";

    public static string Descrivi(bool b) => b ? "vero" : "falso";
}
```
