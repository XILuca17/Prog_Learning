---
title: "Enumerazioni: enum"
type: code
xp: 25
---

# Spiegazione
Un `enum` dà un nome a un insieme di costanti:

```typescript
enum Direzione {
  Nord = "N",
  Sud = "S",
}
let d: Direzione = Direzione.Nord;   // "N"
```

Spesso, al posto degli `enum`, si usa un'unione di letterali (`"N" | "S"`): fanno lo stesso lavoro senza codice in più.

# Esempio
```typescript
enum Livello {
  Facile = 1,
  Medio = 2,
  Difficile = 3,
}
console.log(Livello.Medio * 10);
```

# Esercizio
Definisci `enum Seme { Cuori = "C", Picche = "P" }` e `colore(s: Seme): string` che restituisce `"rosso"` per i cuori e `"nero"` per le picche.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("cuori", colore(Seme.Cuori), "rosso");
eq("picche", colore(Seme.Picche), "nero");
eq("valore", Seme.Cuori, "C");
```

# Suggerimenti
1. `enum Seme { Cuori = "C", Picche = "P" }`
2. Confronta con `Seme.Cuori`.

# Soluzione
```typescript
enum Seme {
  Cuori = "C",
  Picche = "P",
}

function colore(s: Seme): string {
  return s === Seme.Cuori ? "rosso" : "nero";
}
```
