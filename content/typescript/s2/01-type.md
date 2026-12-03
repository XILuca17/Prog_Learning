---
title: "Dare un nome a una forma: type"
type: code
xp: 25
---

# Spiegazione
Con `type` dai un nome alla **forma** di un oggetto e poi lo usi come tipo:

```typescript
type Punto = { x: number; y: number };

const p: Punto = { x: 3, y: 4 };
const q: Punto = { x: 1 };   // errore: manca y
```

# Esempio
```typescript
type Moneta = { valore: number; metallo: string };
const m: Moneta = { valore: 2, metallo: "oro" };
console.log(m.metallo);
```

# Esercizio
Definisci il tipo `Eroe` con `nome` (string) e `vita` (number), e la funzione `colpito(e: Eroe, danno: number): Eroe` che restituisce un **nuovo** eroe con la vita diminuita.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
const ada: Eroe = { nome: "Ada", vita: 100 };
eq("colpito", colpito(ada, 30), { nome: "Ada", vita: 70 });
eq("originale", ada.vita, 100);
// @ts-expect-error: manca la vita
const rotto: Eroe = { nome: "X" };
```

# Suggerimenti
1. `type Eroe = { nome: string; vita: number };`
2. Restituisci `{ ...e, vita: e.vita - danno }`.

# Soluzione
```typescript
type Eroe = { nome: string; vita: number };

function colpito(e: Eroe, danno: number): Eroe {
  return { ...e, vita: e.vita - danno };
}
```
