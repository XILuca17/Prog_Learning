---
title: "Proprietà opzionali"
type: code
xp: 25
---

# Spiegazione
Un `?` dopo il nome rende la proprietà **opzionale**: può mancare, e allora vale `undefined`.

```typescript
type Profilo = { nome: string; motto?: string };
const a: Profilo = { nome: "Ada" };              // ok
const testo = a.motto ?? "nessun motto";        // ?? per il valore di riserva
```

# Esempio
```typescript
type Arma = { nome: string; bonus?: number };
const a: Arma = { nome: "spada" };
console.log(a.bonus ?? 0);
```

# Esercizio
Definisci il tipo `Oggetto` con `nome` (string), `prezzo` (number) e `sconto` **opzionale** (number), e `prezzoFinale(o: Oggetto): number` che applica la percentuale di sconto se c'è.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("senza sconto", prezzoFinale({ nome: "mappa", prezzo: 20 }), 20);
eq("con sconto", prezzoFinale({ nome: "spada", prezzo: 50, sconto: 10 }), 45);
```

# Suggerimenti
1. `sconto?: number` nella definizione.
2. Usa `o.sconto ?? 0`.

# Soluzione
```typescript
type Oggetto = { nome: string; prezzo: number; sconto?: number };

function prezzoFinale(o: Oggetto): number {
  return o.prezzo * (100 - (o.sconto ?? 0)) / 100;
}
```
