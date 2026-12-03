---
title: "Parametri facoltativi e con nome"
type: code
xp: 25
---

# Spiegazione
Un parametro può avere un **valore predefinito**: se non lo passi, usa quello. Chiamando, puoi anche indicare i parametri **per nome**:

```csharp
public static string Saluta(string nome, string saluto = "Ciao")
    => $"{saluto}, {nome}!";

Saluta("Ada")                    // "Ciao, Ada!"
Saluta("Ada", saluto: "Salve")   // "Salve, Ada!"
```

# Esempio
```csharp
static int Potenza(int b, int e = 2) => (int)Math.Pow(b, e);
```

# Esercizio
Nella classe `Bar` scrivi `Barra(int pieni, int totale = 10, char simbolo = '#')`: `pieni` simboli seguiti da trattini fino a `totale` (`Barra(3, 5)` → `"###--"`).

# Codice
```csharp
class Bar
{
    // scrivi qui il metodo Barra
}
```

# Test
```csharp
eq("predefiniti", Bar.Barra(3), "###-------");
eq("totale", Bar.Barra(3, 5), "###--");
eq("per nome", Bar.Barra(2, simbolo: '*', totale: 4), "**--");
```

# Suggerimenti
1. `new string(simbolo, pieni)` ripete un carattere.
2. I predefiniti si scrivono `int totale = 10`.

# Soluzione
```csharp
class Bar
{
    public static string Barra(int pieni, int totale = 10, char simbolo = '#')
    {
        return new string(simbolo, pieni) + new string('-', totale - pieni);
    }
}
```
