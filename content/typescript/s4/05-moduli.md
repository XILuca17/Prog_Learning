---
title: Organizzare il codice
type: order
xp: 30
---

# Spiegazione
Nei progetti reali il codice TypeScript è diviso in **moduli** (file) che si scambiano funzioni e tipi:

```typescript
// matematica.ts
export function somma(a: number, b: number) { return a + b; }
export type Numero = number;

// app.ts
import { somma, type Numero } from "./matematica";
```

Dentro un singolo file si possono raggruppare elementi correlati con i **namespace** (oggi usati poco) oppure, più spesso, con oggetti e classi. Il file `tsconfig.json` configura il compilatore: ad esempio `"strict": true` attiva tutti i controlli più severi (come in questa app).

Buone pratiche: un modulo = una responsabilità, esporta solo il necessario, tipi espliciti nelle funzioni esportate.

# Esempio
```typescript
namespace Geometria {
  export const PI_GRECO = 3.14;
  export function area(r: number) { return PI_GRECO * r * r; }
}
console.log(Geometria.area(2));   // 12.56
```

# Esercizio
Riordina le righe del namespace `Valuta`, che esporta il tipo `Codice`, la tabella dei cambi e la funzione `converti` (gli importi sono arrotondati a 2 decimali).

# Codice
```typescript
namespace Valuta {
  export type Codice = "EUR" | "USD" | "GBP";
  const inEuro: Record<Codice, number> = { EUR: 1, USD: 0.9, GBP: 1.15 };
  export function converti(importo: number, da: Codice, a: Codice): number {
    const euro = importo * inEuro[da];
    return Math.round((euro / inEuro[a]) * 100) / 100;
  }
}
```

# Test
```typescript
eq("USD in EUR", Valuta.converti(100, "USD", "EUR"), 90);
eq("GBP in USD", Valuta.converti(10, "GBP", "USD"), 12.78);
const c: Valuta.Codice = "EUR";
eq("stessa valuta", Valuta.converti(5, c, c), 5);
```

# Suggerimenti
1. Il tipo `Codice` viene prima della tabella, che lo usa.
2. La tabella non è esportata: resta privata nel namespace.
3. Nella funzione prima si converte in euro, poi nella valuta di arrivo.

# Soluzione
```typescript
namespace Valuta {
  export type Codice = "EUR" | "USD" | "GBP";
  const inEuro: Record<Codice, number> = { EUR: 1, USD: 0.9, GBP: 1.15 };
  export function converti(importo: number, da: Codice, a: Codice): number {
    const euro = importo * inEuro[da];
    return Math.round((euro / inEuro[a]) * 100) / 100;
  }
}
```
