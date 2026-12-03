---
title: "Type guard personalizzate"
type: code
xp: 25
---

# Spiegazione
Una funzione che restituisce `x is Tipo` è una **type guard**: se restituisce `true`, TypeScript restringe il tipo dove la usi.

```typescript
type Gatto = { miagola: () => string };
type Cane = { abbaia: () => string };

function eGatto(a: Gatto | Cane): a is Gatto {
  return "miagola" in a;
}
```

# Esempio
```typescript
function eStringa(x: unknown): x is string {
  return typeof x === "string";
}
const v: unknown = "ok";
if (eStringa(v)) console.log(v.toUpperCase());
```

# Esercizio
Definisci `type Punto = { x: number; y: number }` e la type guard `ePunto(v: unknown): v is Punto` (oggetto non null con `x` e `y` numerici). Poi `sommaPunti(lista: unknown[]): number` che somma `x + y` dei soli elementi che sono punti.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("punto", ePunto({ x: 1, y: 2 }), true);
eq("null", ePunto(null), false);
eq("incompleto", ePunto({ x: 1 }), false);
eq("somma", sommaPunti([{ x: 1, y: 2 }, "a", { x: 3, y: 4 }, { x: "5", y: 1 }]), 10);
```

# Suggerimenti
1. Controlla `typeof v === "object" && v !== null` prima di leggere le proprietà.
2. Per leggere `x` su `unknown` puoi usare `(v as Punto).x`.

# Soluzione
```typescript
type Punto = { x: number; y: number };

function ePunto(v: unknown): v is Punto {
  return typeof v === "object" && v !== null && typeof (v as Punto).x === "number" && typeof (v as Punto).y === "number";
}

function sommaPunti(lista: unknown[]): number {
  let s = 0;
  for (const v of lista) if (ePunto(v)) s += v.x + v.y;
  return s;
}
```
