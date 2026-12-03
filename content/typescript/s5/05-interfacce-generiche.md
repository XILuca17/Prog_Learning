---
title: "Interfacce generiche"
type: code
xp: 25
---

# Spiegazione
Anche `type` e `interface` possono avere generici:

```typescript
interface Scatola<T> {
  contenuto: T;
  etichetta: string;
}
const s: Scatola<number> = { contenuto: 42, etichetta: "risposta" };
```

# Esempio
```typescript
type Coppia<T> = { a: T; b: T };
const c: Coppia<string> = { a: "x", b: "y" };
console.log(c.a + c.b);
```

# Esercizio
Definisci `type Risultato<T> = { ok: true; valore: T } | { ok: false; errore: string }` e `dividi(a: number, b: number): Risultato<number>` (errore `"divisione per zero"` se b è 0).

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("ok", dividi(6, 3), { ok: true, valore: 2 });
eq("errore", dividi(1, 0), { ok: false, errore: "divisione per zero" });
const r: Risultato<string> = { ok: true, valore: "x" };
// @ts-expect-error: il valore deve essere string
const r2: Risultato<string> = { ok: true, valore: 3 };
```

# Suggerimenti
1. Il generico va dopo il nome del tipo: `Risultato<T>`.
2. Restituisci uno dei due oggetti.

# Soluzione
```typescript
type Risultato<T> = { ok: true; valore: T } | { ok: false; errore: string };

function dividi(a: number, b: number): Risultato<number> {
  if (b === 0) return { ok: false, errore: "divisione per zero" };
  return { ok: true, valore: a / b };
}
```
