---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti.

# Esempio
```csharp
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```csharp
class Negozio
{
    // scrivi qui i metodi public static
}
```

# Fase 1
Nella classe `Negozio` scrivi `public static int Totale(int prezzo, int quantita)`.

# Test 1
```csharp
eq("totale", Negozio.Totale(12, 5), 60);
```

# Suggerimenti 1
1. `return prezzo * quantita;`
2. Il metodo è `public static`.

# Fase 2
Aggiungi `Scontato(int prezzo, int sconto)` che restituisce un `double` (sconto in percentuale).

# Test 2
```csharp
eq("20%", Negozio.Scontato(50, 20), 40.0);
eq("15%", Negozio.Scontato(10, 15), 8.5);
```

# Suggerimenti 2
1. `prezzo * (100 - sconto) / 100.0`
2. `100.0` dà la virgola.

# Fase 3
Aggiungi `Scontrino(int quantita, int prezzo)` → `"5 pozioni x 12 = 60"`.

# Test 3
```csharp
eq("scontrino", Negozio.Scontrino(5, 12), "5 pozioni x 12 = 60");
```

# Suggerimenti 3
1. Usa l'interpolazione.
2. Riusa `Totale`.

# Suggerimenti
1. `return prezzo * quantita;`
2. Il metodo è `public static`.

# Soluzione
```csharp
class Negozio
{
    public static int Totale(int prezzo, int quantita)
    {
        return prezzo * quantita;
    }

    public static double Scontato(int prezzo, int sconto)
    {
        return prezzo * (100 - sconto) / 100.0;
    }

    public static string Scontrino(int quantita, int prezzo)
    {
        return $"{quantita} pozioni x {prezzo} = {Totale(prezzo, quantita)}";
    }
}
```
