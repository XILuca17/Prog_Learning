---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene.

# Esempio
```csharp
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```csharp
class Scriba
{
    // scrivi qui i metodi public static
}
```

# Fase 1
Nella classe `Scriba` scrivi `Acronimo(string frase)`: le iniziali maiuscole.

# Test 1
```csharp
eq("PNG", Scriba.Acronimo("portable network graphics"), "PNG");
eq("spazi", Scriba.Acronimo("  ciao  mondo "), "CM");
```

# Suggerimenti 1
1. `Split(' ', StringSplitOptions.RemoveEmptyEntries)`
2. Uno `StringBuilder` con `char.ToUpper(p[0])`.

# Fase 2
Aggiungi `Palindroma(string s)` (ignora spazi e maiuscole).

# Test 2
```csharp
eq("Anna", Scriba.Palindroma("Anna"), true);
eq("frase", Scriba.Palindroma("I topi non avevano nipoti"), true);
eq("no", Scriba.Palindroma("pixel"), false);
```

# Suggerimenti 2
1. `s.Replace(" ", "").ToLower()`
2. Confronta le lettere dalle due estremità con un ciclo.

# Fase 3
Aggiungi `Censura(string frase, string parola)`: ogni occorrenza diventa tanti `*`.

# Test 3
```csharp
eq("bug", Scriba.Censura("un bug e un altro bug", "bug"), "un *** e un altro ***");
eq("niente", Scriba.Censura("tutto ok", "bug"), "tutto ok");
```

# Suggerimenti 3
1. `new string('*', parola.Length)`
2. `frase.Replace(parola, ...)`

# Suggerimenti
1. `Split(' ', StringSplitOptions.RemoveEmptyEntries)`
2. Uno `StringBuilder` con `char.ToUpper(p[0])`.

# Soluzione
```csharp
class Scriba
{
    public static string Acronimo(string frase)
    {
        var sb = new StringBuilder();
        foreach (string p in frase.Split(' ', StringSplitOptions.RemoveEmptyEntries))
        {
            sb.Append(char.ToUpper(p[0]));
        }
        return sb.ToString();
    }

    public static bool Palindroma(string s)
    {
        string p = s.Replace(" ", "").ToLower();
        for (int i = 0; i < p.Length / 2; i++)
        {
            if (p[i] != p[p.Length - 1 - i]) return false;
        }
        return true;
    }

    public static string Censura(string frase, string parola)
    {
        return frase.Replace(parola, new string('*', parola.Length));
    }
}
```
