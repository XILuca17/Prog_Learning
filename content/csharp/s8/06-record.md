---
title: "Classi di soli dati: record"
type: code
xp: 25
---

# Spiegazione
Un **record** crea in una riga un tipo immutabile con costruttore, proprietà, uguaglianza per valore e `ToString`:

```csharp
record Punto(int X, int Y)
{
    public int Somma() => X + Y;   // si possono aggiungere metodi
}
var p = new Punto(3, 4);
p.X                          // 3
p == new Punto(3, 4)         // true: confronta i valori
var q = p with { X = 9 };    // una copia con X cambiato
```

# Esempio
```csharp
record Gemma(string Colore, int Valore);
Console.WriteLine(new Gemma("rubino", 50));
```

# Esercizio
Crea il record `Oggetto(string Nome, int Prezzo, int Quantita)` con il metodo `Totale()`.

# Codice
```csharp
// scrivi qui il record Oggetto
```

# Test
```csharp
var o = new Oggetto("pozione", 5, 3);
eq("totale", o.Totale(), 15);
eq("proprietà", o.Nome, "pozione");
check("uguaglianza", o == new Oggetto("pozione", 5, 3), "due record con gli stessi valori sono uguali");
eq("with", (o with { Quantita = 10 }).Totale(), 50);
```

# Suggerimenti
1. `record Oggetto(string Nome, int Prezzo, int Quantita) { ... }`
2. Il metodo deve essere `public`.

# Soluzione
```csharp
record Oggetto(string Nome, int Prezzo, int Quantita)
{
    public int Totale() => Prezzo * Quantita;
}
```
