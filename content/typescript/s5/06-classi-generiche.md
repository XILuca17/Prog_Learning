---
title: "Classi generiche"
type: code
xp: 25
---

# Spiegazione
Una classe può essere generica: il tipo viene fissato quando crei l'oggetto.

```typescript
class Pila<T> {
  private elementi: T[] = [];
  metti(x: T): void { this.elementi.push(x); }
  togli(): T | undefined { return this.elementi.pop(); }
}
const p = new Pila<number>();
```

# Esempio
```typescript
class Cassetto<T> {
  constructor(public oggetto: T) {}
}
console.log(new Cassetto("chiave").oggetto);
```

# Esercizio
Scrivi la classe `Coda<T>` con i metodi `entra(x: T): void`, `esce(): T | undefined` (il primo entrato) e il getter `lunghezza`.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
const c = new Coda<string>();
c.entra("Ada");
c.entra("Bob");
eq("lunghezza", c.lunghezza, 2);
eq("esce il primo", c.esce(), "Ada");
// @ts-expect-error: è una coda di stringhe
c.entra(3);
```

# Suggerimenti
1. `class Coda<T> { private elementi: T[] = []; ... }`
2. `shift()` toglie il primo elemento.

# Soluzione
```typescript
class Coda<T> {
  private elementi: T[] = [];

  entra(x: T): void {
    this.elementi.push(x);
  }

  esce(): T | undefined {
    return this.elementi.shift();
  }

  get lunghezza(): number {
    return this.elementi.length;
  }
}
```
