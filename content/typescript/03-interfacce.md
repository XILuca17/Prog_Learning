---
title: Interfacce
type: fill
xp: 25
---

# Spiegazione
Un'**interfaccia** descrive la *forma* di un oggetto: quali proprietà ha e di che tipo.

```typescript
interface Eroe {
  nome: string;
  vite: number;
  arma?: string;     // facoltativa
}

const e: Eroe = { nome: "Ada", vite: 3 };
```

Se manca una proprietà obbligatoria, o ha il tipo sbagliato, il compilatore protesta. Gli array si scrivono `Eroe[]`.

# Esempio
```typescript
interface Punto { x: number; y: number; }
function distanzaDaOrigine(p: Punto): number {
  return Math.sqrt(p.x * p.x + p.y * p.y);
}
console.log(distanzaDaOrigine({ x: 3, y: 4 })); // 5
```

# Esercizio
Completa l'interfaccia `Libro` e la funzione `titoliLunghi`, che restituisce i titoli dei libri con **più di** `minPagine` pagine.

# Codice
```typescript
interface Libro {
  titolo: ___;
  pagine: ___;
}

function titoliLunghi(libri: ___[], minPagine: number): string[] {
  return libri.filter(l => l.pagine > minPagine).map(l => l.___);
}
```

# Test
```typescript
const biblioteca: Libro[] = [
  { titolo: "Il codice segreto", pagine: 320 },
  { titolo: "Pixel e bit", pagine: 90 },
  { titolo: "Algoritmi per draghi", pagine: 500 },
];
eq("oltre 100", titoliLunghi(biblioteca, 100), ["Il codice segreto", "Algoritmi per draghi"]);
eq("oltre 400", titoliLunghi(biblioteca, 400), ["Algoritmi per draghi"]);
eq("lista vuota", titoliLunghi([], 10), []);
```

# Suggerimenti
1. Il titolo è un testo (`string`), le pagine sono un numero (`number`).
2. Il parametro `libri` è un array di `Libro`.
3. Dal libro devi prendere la proprietà `titolo`.

# Soluzione
```typescript
interface Libro {
  titolo: string;
  pagine: number;
}

function titoliLunghi(libri: Libro[], minPagine: number): string[] {
  return libri.filter(l => l.pagine > minPagine).map(l => l.titolo);
}
```
