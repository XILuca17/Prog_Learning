---
title: "Boss: il magazzino della gilda"
type: boss
xp: 140
---

# Spiegazione
Il Re Slime ha messo a soqquadro il magazzino della gilda. Rimettilo in ordine con **Dictionary, LINQ, stringhe interpolate e operatori sui null**.

# Esempio
```csharp
var scorte = new Dictionary<string, int>();
```

# Esercizio
Implementa la classe `Magazzino`. Ogni articolo ha un nome, una quantità e un prezzo unitario (in monete intere).

# Codice
```csharp
class Magazzino {
    public void Carica(string articolo, int quantita, int prezzo) {}
    public bool Scarica(string articolo, int quantita) { return true; }
    public int Quantita(string articolo) { return -1; }
    public int ValoreTotale() { return -1; }
    public List<string> SottoScorta(int soglia) { return null; }
    public string Inventario() { return null; }
}
```

# Fase 1
`Carica` aggiunge la quantità all'articolo (creandolo se serve) e aggiorna il prezzo all'ultimo indicato. `Scarica` toglie la quantità se disponibile e restituisce `true`, altrimenti non cambia nulla e restituisce `false`. `Quantita` restituisce la quantità (0 se l'articolo non esiste).

# Test 1
```csharp
var m = new Magazzino();
m.Carica("frecce", 50, 1);
m.Carica("pozioni", 5, 20);
m.Carica("frecce", 10, 2);
eq("frecce", m.Quantita("frecce"), 60);
eq("scarica ok", m.Scarica("pozioni", 3), true);
eq("pozioni", m.Quantita("pozioni"), 2);
eq("scarica troppo", m.Scarica("pozioni", 5), false);
eq("pozioni invariate", m.Quantita("pozioni"), 2);
eq("scarica inesistente", m.Scarica("scudi", 1), false);
eq("inesistente", m.Quantita("scudi"), 0);
```

# Fase 2
`ValoreTotale` restituisce la somma di quantità × prezzo di tutti gli articoli; `SottoScorta(soglia)` restituisce i nomi degli articoli con quantità **minore** della soglia, dal meno fornito (a parità per nome). Usa LINQ.

# Test 2
```csharp
var m2 = new Magazzino();
m2.Carica("frecce", 60, 2);
m2.Carica("pozioni", 2, 20);
m2.Carica("elmi", 2, 30);
m2.Carica("torce", 7, 1);
eq("valore", m2.ValoreTotale(), 227);
eq("sotto scorta", m2.SottoScorta(10), new List<string> { "elmi", "pozioni", "torce" });
eq("niente sotto", m2.SottoScorta(1), new List<string>());
```

# Fase 3
`Inventario` restituisce una riga per articolo in ordine alfabetico, nel formato `nome: quantità x prezzo = totale`, separate da `\n`; gli articoli con quantità 0 vanno **esclusi**; se non c'è niente restituisce `"magazzino vuoto"`.

# Test 3
```csharp
var m3 = new Magazzino();
eq("vuoto", m3.Inventario(), "magazzino vuoto");
m3.Carica("spade", 2, 50);
m3.Carica("archi", 1, 40);
m3.Carica("corde", 3, 5);
m3.Scarica("corde", 3);
eq("inventario", m3.Inventario(), "archi: 1 x 40 = 40\nspade: 2 x 50 = 100");
```

# Suggerimenti
1. Usa due dizionari (`quantita` e `prezzo`) oppure un dizionario di una piccola classe/record. `GetValueOrDefault` è comodo per leggere le quantità.
2. `q.Sum(kv => kv.Value * prezzi[kv.Key])` e `q.Where(...).OrderBy(kv => kv.Value).ThenBy(kv => kv.Key).Select(kv => kv.Key).ToList()`.
3. Costruisci le righe con LINQ e `$"{nome}: {q} x {p} = {q * p}"`, poi `string.Join("\n", righe)`.

# Soluzione
```csharp
class Magazzino {
    private readonly Dictionary<string, int> quantita = new();
    private readonly Dictionary<string, int> prezzi = new();

    public void Carica(string articolo, int q, int prezzo) {
        quantita[articolo] = quantita.GetValueOrDefault(articolo) + q;
        prezzi[articolo] = prezzo;
    }

    public bool Scarica(string articolo, int q) {
        if (quantita.GetValueOrDefault(articolo) < q || !quantita.ContainsKey(articolo)) return false;
        quantita[articolo] -= q;
        return true;
    }

    public int Quantita(string articolo) => quantita.GetValueOrDefault(articolo);

    public int ValoreTotale() => quantita.Sum(kv => kv.Value * prezzi[kv.Key]);

    public List<string> SottoScorta(int soglia) =>
        quantita.Where(kv => kv.Value < soglia).OrderBy(kv => kv.Value).ThenBy(kv => kv.Key, StringComparer.Ordinal).Select(kv => kv.Key).ToList();

    public string Inventario() {
        var righe = quantita.Where(kv => kv.Value > 0)
            .OrderBy(kv => kv.Key, StringComparer.Ordinal)
            .Select(kv => $"{kv.Key}: {kv.Value} x {prezzi[kv.Key]} = {kv.Value * prezzi[kv.Key]}")
            .ToList();
        return righe.Count == 0 ? "magazzino vuoto" : string.Join("\n", righe);
    }
}
```
