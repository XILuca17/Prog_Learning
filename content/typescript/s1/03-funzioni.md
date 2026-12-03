---
title: "Tipi nelle funzioni"
type: code
xp: 25
---

# Spiegazione
Nelle funzioni si annotano i **parametri** (obbligatorio in modalità `strict`) e, se vuoi, il **tipo di ritorno** dopo le parentesi:

```typescript
function area(base: number, altezza: number): number {
  return base * altezza;
}
```

Una funzione che non restituisce nulla ha tipo di ritorno `void`.

# Esempio
```typescript
function saluta(nome: string): string {
  return `Ciao ${nome}`;
}
console.log(saluta("Ada"));
```

# Esercizio
Scrivi `media(a: number, b: number): number` che restituisce la media dei due numeri.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("4 e 6", media(4, 6), 5);
// @ts-expect-error: i parametri devono essere number
media("4", 6);
```

# Suggerimenti
1. Annota entrambi i parametri con `: number`.
2. Il tipo di ritorno va dopo le parentesi: `): number {`.

# Soluzione
```typescript
function media(a: number, b: number): number {
  return (a + b) / 2;
}
```
