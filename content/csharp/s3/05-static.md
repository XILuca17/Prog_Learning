---
title: static, extension method e operatori
type: bug
xp: 35
---

# Spiegazione
- I membri **`static`** appartengono alla classe e sono condivisi da tutte le istanze.
- Gli **extension method** aggiungono metodi a tipi esistenti (anche `string` o `int`!): sono metodi `static` in una classe `static`, con `this` davanti al primo parametro.
- Si possono ridefinire gli **operatori** per i propri tipi con `public static ... operator +(...)`.

```csharp
static class Estensioni {
    public static bool EPari(this int n) => n % 2 == 0;
    public static string Ripeti(this string s, int volte) => string.Concat(Enumerable.Repeat(s, volte));
}
4.EPari();            // true
"ab".Ripeti(3);       // "ababab"

readonly struct Monete {
    public int Valore { get; }
    public Monete(int v) => Valore = v;
    public static Monete operator +(Monete a, Monete b) => new(a.Valore + b.Valore);
}
```

LINQ stesso è fatto di extension method su `IEnumerable<T>`!

# Esempio
```csharp
public static T Secondo<T>(this IEnumerable<T> s) => s.Skip(1).First();
```

# Esercizio
`Contatore.Creati` deve contare **tutti** i contatori creati; `Capitalizza` è un extension method di `string`; `Vettore` deve sommarsi con `+` e moltiplicarsi per un intero. Correggi i bug.

# Codice
```csharp
class Contatore {
    public int Creati;
    public Contatore() { Creati++; }
}

static class Estensioni {
    public static string Capitalizza(string s) =>
        s.Length == 0 ? s : char.ToUpper(s[0]) + s.Substring(1);
}

record Vettore(int X, int Y) {
    public static Vettore operator +(Vettore a, Vettore b) => new(a.X + b.X, a.Y + b.X);
    public static Vettore operator *(Vettore a, int k) => new(a.X * k, a.Y);
}
```

# Test
```csharp
new Contatore(); new Contatore(); new Contatore();
eq("creati", Contatore.Creati, 3);
eq("capitalizza", "drago".Capitalizza(), "Drago");
eq("vuota", "".Capitalizza(), "");
eq("somma", new Vettore(1, 2) + new Vettore(10, 20), new Vettore(11, 22));
eq("prodotto", new Vettore(2, 3) * 4, new Vettore(8, 12));
```

# Suggerimenti
1. Il contatore va condiviso: `public static int Creati;`.
2. Un extension method ha `this` davanti al primo parametro: `Capitalizza(this string s)`.
3. Controlla le formule: la Y della somma usa `b.Y`, e il prodotto deve moltiplicare anche la Y.

# Soluzione
```csharp
class Contatore {
    public static int Creati;
    public Contatore() { Creati++; }
}

static class Estensioni {
    public static string Capitalizza(this string s) =>
        s.Length == 0 ? s : char.ToUpper(s[0]) + s.Substring(1);
}

record Vettore(int X, int Y) {
    public static Vettore operator +(Vettore a, Vettore b) => new(a.X + b.X, a.Y + b.Y);
    public static Vettore operator *(Vettore a, int k) => new(a.X * k, a.Y * k);
}
```
