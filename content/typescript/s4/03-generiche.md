---
title: Classi generiche
type: bug
xp: 30
---

# Spiegazione
Anche le classi possono essere generiche, con vincoli e valori predefiniti:

```typescript
class Cache<K, V> {
  private dati = new Map<K, V>();
  get(k: K): V | undefined { return this.dati.get(k); }
  set(k: K, v: V): this { this.dati.set(k, v); return this; }  // "this" permette di concatenare
}

interface ConId { id: number }
class Archivio<T extends ConId> {       // accetta solo oggetti con un id
  private elementi: T[] = [];
  aggiungi(e: T) { this.elementi.push(e); }
  trova(id: number): T | undefined { return this.elementi.find((e) => e.id === id); }
}
```

# Esempio
```typescript
const c = new Cache<string, number>().set("a", 1).set("b", 2);
console.log(c.get("b"));   // 2
```

# Esercizio
La classe `Coda<T>` (il primo che entra è il primo che esce) ha dei bug di tipo e di logica: correggili.

# Codice
```typescript
class Coda<T> {
  private elementi: T[] = [];

  entra(x: T): void {
    this.elementi.push(x);
  }

  esci(): T {
    return this.elementi.pop();
  }

  get lunghezza(): number {
    return this.elementi.length;
  }
}
```

# Test
```typescript
const c = new Coda<string>();
c.entra("primo");
c.entra("secondo");
eq("esce il primo", c.esci(), "primo");
eq("lunghezza", c.lunghezza, 1);
c.esci();
eq("coda vuota", c.esci(), undefined);
```

# Suggerimenti
1. Una coda fa uscire il **primo** elemento: `shift()`, non `pop()` (che toglie l'ultimo).
2. Quando la coda è vuota il metodo restituisce `undefined`: il tipo di ritorno deve essere `T | undefined`.

# Soluzione
```typescript
class Coda<T> {
  private elementi: T[] = [];

  entra(x: T): void {
    this.elementi.push(x);
  }

  esci(): T | undefined {
    return this.elementi.shift();
  }

  get lunghezza(): number {
    return this.elementi.length;
  }
}
```
