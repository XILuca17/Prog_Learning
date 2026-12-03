---
title: "Vincoli: extends"
type: code
xp: 25
---

# Spiegazione
Con `T extends Qualcosa` il generico deve avere **almeno** quella forma, così puoi usarne le proprietà:

```typescript
function piuLungo<T extends { length: number }>(a: T, b: T): T {
  return a.length >= b.length ? a : b;
}
piuLungo("ciao", "hey");    // ok
piuLungo(3, 4);             // errore: i numeri non hanno length
```

# Esempio
```typescript
function nome<T extends { nome: string }>(x: T): string {
  return x.nome.toUpperCase();
}
console.log(nome({ nome: "ada", eta: 3 }));
```

# Esercizio
Scrivi `piuCaro<T extends { prezzo: number }>(lista: T[]): T` che restituisce l'elemento con il prezzo più alto (la lista non è vuota).

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
const top = piuCaro([{ nome: "spada", prezzo: 50 }, { nome: "arco", prezzo: 70 }]);
eq("più caro", top.nome, "arco");
// @ts-expect-error: servono oggetti con prezzo
piuCaro([1, 2]);
```

# Suggerimenti
1. `<T extends { prezzo: number }>`
2. Il risultato è `T`, quindi `top.nome` resta accessibile.

# Soluzione
```typescript
function piuCaro<T extends { prezzo: number }>(lista: T[]): T {
  let migliore = lista[0];
  for (const x of lista) if (x.prezzo > migliore.prezzo) migliore = x;
  return migliore;
}
```
