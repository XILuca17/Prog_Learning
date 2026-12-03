---
title: "Boss: il controllore di tipi"
type: boss
xp: 120
---

# Spiegazione
Il primo boss accetta solo codice ben tipizzato.

# Esempio
```typescript
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```typescript
// scrivi qui
```

# Fase 1
Scrivi `prezzoTotale(prezzi: number[], sconto: number): number`: la somma dei prezzi meno la percentuale di sconto.

# Test 1
```typescript
eq("totale", prezzoTotale([10, 30], 25), 30);
// @ts-expect-error
prezzoTotale([10], "25");
```

# Suggerimenti 1
1. Somma con un ciclo, poi `* (100 - sconto) / 100`.
2. Annota tutti i parametri.

# Fase 2
Scrivi `etichetta(nome: string, quantita: number): string` che restituisce ad esempio `"3 x mela"`.

# Test 2
```typescript
eq("etichetta", etichetta("mela", 3), "3 x mela");
```

# Suggerimenti 2
1. Una template string.
2. `return `${quantita} x ${nome}`;`

# Fase 3
Scrivi `leggiQuantita(x: unknown): number`: restituisce `x` se è un number intero positivo, altrimenti 1.

# Test 3
```typescript
eq("valido", leggiQuantita(4), 4);
eq("stringa", leggiQuantita("4"), 1);
eq("negativo", leggiQuantita(-2), 1);
eq("decimale", leggiQuantita(1.5), 1);
```

# Suggerimenti 3
1. Prima `typeof x === "number"`.
2. Poi `Number.isInteger(x) && x > 0`.

# Suggerimenti
1. Somma con un ciclo, poi `* (100 - sconto) / 100`.
2. Annota tutti i parametri.

# Soluzione
```typescript
function prezzoTotale(prezzi: number[], sconto: number): number {
  let s = 0;
  for (const p of prezzi) s += p;
  return s * (100 - sconto) / 100;
}

function etichetta(nome: string, quantita: number): string {
  return `${quantita} x ${nome}`;
}

function leggiQuantita(x: unknown): number {
  if (typeof x === "number" && Number.isInteger(x) && x > 0) return x;
  return 1;
}
```
