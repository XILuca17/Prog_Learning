---
title: "Proprietà nel costruttore"
type: code
xp: 25
---

# Spiegazione
Scorciatoia: scrivendo un modificatore (`public`, `private`, `readonly`) davanti a un parametro del costruttore, TypeScript crea e assegna la proprietà da solo.

```typescript
class Punto {
  constructor(public x: number, public y: number) {}
}
// equivale a dichiarare x e y e scrivere this.x = x; this.y = y;
```

# Esempio
```typescript
class Carta {
  constructor(public readonly seme: string, public valore: number) {}
}
const c = new Carta("cuori", 7);
console.log(c.seme, c.valore);
```

# Esercizio
Scrivi la classe `Eroe` con il costruttore `(public readonly nome: string, private vita: number = 100)` e i metodi `colpito(d: number): void` (minimo 0) e `vivo(): boolean`.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
const e = new Eroe("Ada", 10);
e.colpito(4);
eq("vivo", e.vivo(), true);
e.colpito(50);
eq("sconfitto", e.vivo(), false);
eq("nome", new Eroe("Bob").nome, "Bob");
// @ts-expect-error: nome è readonly
e.nome = "X";
```

# Suggerimenti
1. Il costruttore può avere il corpo vuoto `{}`.
2. Nei metodi usa `this.vita`.

# Soluzione
```typescript
class Eroe {
  constructor(public readonly nome: string, private vita: number = 100) {}

  colpito(d: number): void {
    this.vita = Math.max(0, this.vita - d);
  }

  vivo(): boolean {
    return this.vita > 0;
  }
}
```
