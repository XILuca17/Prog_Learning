---
title: Metodi e switch
type: bug
xp: 25
---

# Spiegazione
I metodi stanno dentro le classi. Un metodo `static` si chiama con `NomeClasse.Metodo(...)`:

```csharp
public static class Mate {
    public static int Quadrato(int n) {
        return n * n;
    }
}
```

L'**espressione switch** sceglie un valore in base a dei casi:

```csharp
string nome = giorno switch {
    1 => "lunedì",
    2 => "martedì",
    _ => "altro"       // _ = tutti gli altri casi
};
```

# Esempio
```csharp
public static string Taglia(int cm) => cm switch {
    < 100 => "piccolo",
    < 180 => "medio",
    _ => "grande"
};
```

# Esercizio
`Prezzo(int eta, bool studente)` deve restituire il prezzo del biglietto: **0** sotto i 6 anni, **5** per gli studenti (dai 6 anni in su), **8** per tutti gli altri. Correggi i bug.

# Codice
```csharp
public static class Biglietteria {
    public static int Prezzo(int eta, bool studente) {
        if (eta <= 6) {
            return 0;
        }
        if (studente = true) {
            return 5;
        }
        return 8;
    }
}
```

# Test
```csharp
eq("bambino", Biglietteria.Prezzo(4, false), 0);
eq("6 anni non studente", Biglietteria.Prezzo(6, false), 8);
eq("6 anni studente", Biglietteria.Prezzo(6, true), 5);
eq("studente", Biglietteria.Prezzo(20, true), 5);
eq("adulto", Biglietteria.Prezzo(40, false), 8);
```

# Suggerimenti
1. "Sotto i 6 anni" significa che 6 anni **non** è gratis: `<` o `<=`?
2. `studente = true` è un'assegnazione! Per controllare un `bool` basta `if (studente)`.

# Soluzione
```csharp
public static class Biglietteria {
    public static int Prezzo(int eta, bool studente) {
        if (eta < 6) {
            return 0;
        }
        if (studente) {
            return 5;
        }
        return 8;
    }
}
```
