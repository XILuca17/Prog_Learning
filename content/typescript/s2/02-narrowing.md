---
title: Restringere i tipi
type: bug
xp: 30
---

# Spiegazione
Quando una variabile può avere più tipi (unione), TypeScript ti obbliga a **restringere** il tipo prima di usarla. Si fa con dei controlli che il compilatore capisce:

- `typeof x === "string"` per i tipi primitivi
- `Array.isArray(x)` per gli array
- `x instanceof Date` per le classi
- `"proprieta" in x` per gli oggetti
- `x !== null` / `x !== undefined`

```typescript
function lunghezza(x: string | string[] | null): number {
  if (x === null) return 0;
  if (typeof x === "string") return x.length;   // qui x è string
  return x.join("").length;                     // qui x è string[]
}
```

# Esempio
```typescript
type Gatto = { miagola(): string };
type Cane = { abbaia(): string };
const verso = (a: Gatto | Cane) => ("miagola" in a ? a.miagola() : a.abbaia());
```

# Esercizio
`formatta(valore)` accetta un numero, una stringa, una data o `null` e deve restituire: i numeri con 2 decimali, le stringhe in maiuscolo, le date nel formato `AAAA-MM-GG`, e `"—"` per `null`. Il codice non compila: correggilo.

# Codice
```typescript
function formatta(valore: number | string | Date | null): string {
  if (typeof valore === "number") {
    return valore.toFixed(2);
  }
  if (typeof valore === "Date") {
    return valore.toISOString().slice(0, 10);
  }
  return valore.toUpperCase();
}
```

# Test
```typescript
eq("numero", formatta(3.14159), "3.14");
eq("stringa", formatta("ciao"), "CIAO");
eq("data", formatta(new Date("2026-12-01T10:00:00Z")), "2026-12-01");
eq("null", formatta(null), "—");
```

# Suggerimenti
1. `typeof` restituisce solo nomi di tipi primitivi (`"object"` per le date): per le classi si usa `instanceof Date`.
2. Prima di chiamare `toUpperCase` devi escludere `null`: TypeScript te lo segnala.

# Soluzione
```typescript
function formatta(valore: number | string | Date | null): string {
  if (valore === null) {
    return "—";
  }
  if (typeof valore === "number") {
    return valore.toFixed(2);
  }
  if (valore instanceof Date) {
    return valore.toISOString().slice(0, 10);
  }
  return valore.toUpperCase();
}
```
