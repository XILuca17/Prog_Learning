---
title: "Cercare: IndexOf e Contains"
type: code
xp: 25
---

# Spiegazione
```csharp
"banana".IndexOf("nan")      // 2
"banana".IndexOf("x")        // -1 (non c'è)
"banana".IndexOf("a", 2)     // 3 (cerca da 2 in poi)
"banana".Contains("ana")     // true
"banana".Replace("a", "o")   // "bonono"
```

# Esempio
```csharp
string f = "il drago rosso";
Console.WriteLine(f.Contains("drago") + " " + f.IndexOf("rosso"));
```

# Esercizio
Nella classe `Testi` completa `Conta(string testo, string parola)`: quante volte compare `parola` (anche sovrapposta).

# Codice
```csharp
class Testi
{
    public static int Conta(string testo, string parola)
    {
        // scrivi qui
        return -1;
    }
}
```

# Test
```csharp
eq("an", Testi.Conta("banana", "an"), 2);
eq("sovrapposte", Testi.Conta("aaa", "aa"), 2);
eq("nessuna", Testi.Conta("ciao", "x"), 0);
```

# Suggerimenti
1. Un ciclo finché `IndexOf` non dà -1.
2. Riparti da `pos + 1`.

# Soluzione
```csharp
class Testi
{
    public static int Conta(string testo, string parola)
    {
        int n = 0;
        int pos = testo.IndexOf(parola);
        while (pos != -1)
        {
            n++;
            pos = testo.IndexOf(parola, pos + 1);
        }
        return n;
    }
}
```
