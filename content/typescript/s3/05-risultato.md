---
title: Il tipo Risultato
type: order
xp: 30
---

# Spiegazione
Invece di lanciare eccezioni, molti progetti TypeScript restituiscono un tipo **Risultato** che contiene o il valore o l'errore. Così il compilatore ti **obbliga** a gestire entrambi i casi:

```typescript
type Risultato<T, E = string> =
  | { ok: true; valore: T }
  | { ok: false; errore: E };

function dividi(a: number, b: number): Risultato<number> {
  if (b === 0) return { ok: false, errore: "divisione per zero" };
  return { ok: true, valore: a / b };
}

const r = dividi(6, 3);
if (r.ok) console.log(r.valore);   // qui TypeScript sa che c'è valore
else console.log(r.errore);
```

È lo stesso stile di Rust (`Result`) e Swift.

# Esempio
```typescript
const okDi = <T>(valore: T): Risultato<T> => ({ ok: true, valore });
```

# Esercizio
Riordina le righe: definisci il tipo `Risultato<T>` e la funzione `leggiEta(testo)` che converte una stringa in età (intero tra 0 e 150) oppure restituisce un errore.

# Codice
```typescript
type Risultato<T> = { ok: true; valore: T } | { ok: false; errore: string };
function leggiEta(testo: string): Risultato<number> {
  const n = Number(testo);
  if (!Number.isInteger(n)) return { ok: false, errore: "non è un intero" };
  if (n < 0 || n > 150) return { ok: false, errore: "fuori intervallo" };
  return { ok: true, valore: n };
}
```

# Test
```typescript
eq("valida", leggiEta("36"), { ok: true, valore: 36 });
eq("testo", leggiEta("ciao"), { ok: false, errore: "non è un intero" });
eq("troppo grande", leggiEta("200"), { ok: false, errore: "fuori intervallo" });
const r = leggiEta("12");
eq("uso sicuro", r.ok ? r.valore + 1 : -1, 13);
```

# Suggerimenti
1. Il tipo viene prima della funzione che lo usa.
2. Prima si converte il testo, poi i due controlli, infine il risultato valido.

# Soluzione
```typescript
type Risultato<T> = { ok: true; valore: T } | { ok: false; errore: string };
function leggiEta(testo: string): Risultato<number> {
  const n = Number(testo);
  if (!Number.isInteger(n)) return { ok: false, errore: "non è un intero" };
  if (n < 0 || n > 150) return { ok: false, errore: "fuori intervallo" };
  return { ok: true, valore: n };
}
```
