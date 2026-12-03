---
title: "Generics"
type: code
xp: 25
---

# Spiegazione
I **generics** rendono una classe o un metodo valido per qualsiasi tipo, indicato tra `< >` (come `List<string>`):

```csharp
class Scatola<T>
{
    T contenuto;
    public Scatola(T c) { contenuto = c; }
    public T Apri() => contenuto;
}

public static T Primo<T>(List<T> v) => v[0];
```

# Esempio
```csharp
class Coppia<A, B>
{
    public A Primo;
    public B Secondo;
}
```

# Esercizio
Crea la classe generica `Pila<T>` con `Metti(T x)`, `T Togli()` (l'ultimo messo), `bool Vuota()` e la proprietà `Quanti`, usando una `List<T>` privata.

# Codice
```csharp
class Pila<T>
{
    // scrivi qui
}
```

# Test
```csharp
var p = new Pila<int>();
p.Metti(1);
p.Metti(2);
p.Metti(3);
eq("quanti", p.Quanti, 3);
eq("ultimo", p.Togli(), 3);
var s = new Pila<string>();
s.Metti("a");
eq("string", s.Togli(), "a");
eq("vuota", s.Vuota(), true);
```

# Suggerimenti
1. `class Pila<T> { readonly List<T> dati = new List<T>(); ... }`
2. `public int Quanti => dati.Count;`

# Soluzione
```csharp
class Pila<T>
{
    readonly List<T> dati = new List<T>();

    public int Quanti => dati.Count;

    public void Metti(T x) => dati.Add(x);

    public T Togli()
    {
        T x = dati[dati.Count - 1];
        dati.RemoveAt(dati.Count - 1);
        return x;
    }

    public bool Vuota() => dati.Count == 0;
}
```
