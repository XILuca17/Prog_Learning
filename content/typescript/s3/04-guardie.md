---
title: Type guard personalizzati
type: bug
xp: 30
---

# Spiegazione
Quando i dati arrivano dall'esterno (JSON, rete, input) il loro tipo è `unknown`: TypeScript non ti lascia usarli finché non li controlli.

Una **type guard** è una funzione che restituisce un **predicato di tipo** `x is Tipo`: se restituisce `true`, il compilatore sa che `x` ha quel tipo.

```typescript
interface Utente { nome: string; eta: number }

function èUtente(x: unknown): x is Utente {
  return (
    typeof x === "object" && x !== null &&
    typeof (x as any).nome === "string" &&
    typeof (x as any).eta === "number"
  );
}

const dati: unknown = JSON.parse('{"nome":"Ada","eta":36}');
if (èUtente(dati)) console.log(dati.nome);   // qui dati è Utente
```

Esistono anche le **asserzioni** `asserts x is T`: lanciano un errore se il controllo fallisce.

# Esempio
```typescript
const èNumero = (x: unknown): x is number => typeof x === "number" && !Number.isNaN(x);
const numeri = [1, "a", 2, null].filter(èNumero);   // number[]
```

# Esercizio
`èPunto` deve riconoscere gli oggetti `{ x: number, y: number }` e `soloPunti` deve filtrare un array di valori sconosciuti tenendo solo i punti, con il tipo `Punto[]`. Il codice non compila: correggilo.

# Codice
```typescript
interface Punto { x: number; y: number }

function èPunto(v: unknown): boolean {
  if (typeof v !== "object" || v === null) return false;
  const o = v as Record<string, unknown>;
  return typeof o.x === "number" && typeof o.y === "number";
}

function soloPunti(valori: unknown[]): Punto[] {
  return valori.filter(èPunto);
}

function sommaX(valori: unknown[]): number {
  return soloPunti(valori).reduce((s, p) => s + p.x, 0);
}
```

# Test
```typescript
const misti: unknown[] = [{ x: 1, y: 2 }, "punto", { x: 5 }, null, { x: 3, y: 0 }];
eq("solo punti", soloPunti(misti), [{ x: 1, y: 2 }, { x: 3, y: 0 }]);
eq("somma x", sommaX(misti), 4);
eq("non punto", èPunto({ x: "1", y: 2 }), false);
```

# Suggerimenti
1. Leggi l'errore: `filter` con una funzione che restituisce `boolean` produce ancora `unknown[]`.
2. Il tipo di ritorno di `èPunto` deve essere il predicato `v is Punto`.

# Soluzione
```typescript
interface Punto { x: number; y: number }

function èPunto(v: unknown): v is Punto {
  if (typeof v !== "object" || v === null) return false;
  const o = v as Record<string, unknown>;
  return typeof o.x === "number" && typeof o.y === "number";
}

function soloPunti(valori: unknown[]): Punto[] {
  return valori.filter(èPunto);
}

function sommaX(valori: unknown[]): number {
  return soloPunti(valori).reduce((s, p) => s + p.x, 0);
}
```
