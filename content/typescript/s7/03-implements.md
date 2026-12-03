---
title: "Classi che rispettano un contratto: implements"
type: code
xp: 25
---

# Spiegazione
`implements` obbliga una classe ad avere tutto quello che chiede un'interfaccia. Classi diverse possono rispettare la stessa interfaccia ed essere usate allo stesso modo:

```typescript
interface Forma {
  area(): number;
}
class Quadrato implements Forma {
  constructor(private lato: number) {}
  area(): number { return this.lato ** 2; }
}
```

# Esempio
```typescript
interface Suono { verso(): string }
class Gatto implements Suono {
  verso(): string { return "miao"; }
}
console.log(new Gatto().verso());
```

# Esercizio
Data l'interfaccia `Forma` (già scritta), crea `Rettangolo(base, altezza)` e `Cerchio(raggio)` che la implementano, e `areaTotale(forme: Forma[]): number`.

# Codice
```typescript
interface Forma {
  area(): number;
}

// scrivi qui
```

# Test
```typescript
eq("rettangolo", new Rettangolo(2, 3).area(), 6);
eq("totale", areaTotale([new Rettangolo(1, 1), new Cerchio(1)]), 1 + Math.PI);
```

# Suggerimenti
1. `class Rettangolo implements Forma { ... }`
2. Ogni classe deve avere il metodo `area(): number`.

# Soluzione
```typescript
interface Forma {
  area(): number;
}

class Rettangolo implements Forma {
  constructor(private base: number, private altezza: number) {}
  area(): number {
    return this.base * this.altezza;
  }
}

class Cerchio implements Forma {
  constructor(private raggio: number) {}
  area(): number {
    return Math.PI * this.raggio ** 2;
  }
}

function areaTotale(forme: Forma[]): number {
  return forme.reduce((s, f) => s + f.area(), 0);
}
```
