---
title: Generici
type: order
xp: 30
---

# Spiegazione
I **generici** permettono di scrivere funzioni e classi che funzionano con **qualsiasi tipo**, senza perdere il controllo dei tipi. Il tipo diventa un parametro, di solito chiamato `T`:

```typescript
function primo<T>(lista: T[]): T | undefined {
  return lista[0];
}
const n = primo([1, 2, 3]);      // n è number | undefined
const s = primo(["a", "b"]);     // s è string | undefined
```

Funziona anche con le classi: `class Scatola<T> { ... }`.

# Esempio
```typescript
class Scatola<T> {
  constructor(public contenuto: T) {}
  apri(): T {
    return this.contenuto;
  }
}
console.log(new Scatola<string>("tesoro").apri());
```

# Esercizio
Riordina le righe per creare la classe generica `Pila<T>` (una pila: l'ultimo elemento inserito è il primo a uscire) con:
- `metti(x: T)` che aggiunge in cima
- `togli(): T | undefined` che rimuove e restituisce l'elemento in cima
- `get dimensione(): number`

# Codice
```typescript
class Pila<T> {
  private elementi: T[] = [];
  metti(x: T): void {
    this.elementi.push(x);
  }
  togli(): T | undefined {
    return this.elementi.pop();
  }
  get dimensione(): number {
    return this.elementi.length;
  }
}
```

# Test
```typescript
const p = new Pila<number>();
p.metti(1);
p.metti(2);
p.metti(3);
eq("dimensione 3", p.dimensione, 3);
eq("esce l'ultimo", p.togli(), 3);
eq("poi il penultimo", p.togli(), 2);
eq("dimensione 1", p.dimensione, 1);
const parole = new Pila<string>();
eq("pila vuota", parole.togli(), undefined);
```

# Suggerimenti
1. La prima riga dichiara la classe, la seconda il campo privato `elementi`.
2. Ogni metodo è formato da: riga di apertura, una riga di corpo, `}` di chiusura.
3. L'ultima riga è la `}` della classe, senza rientro.

# Soluzione
```typescript
class Pila<T> {
  private elementi: T[] = [];
  metti(x: T): void {
    this.elementi.push(x);
  }
  togli(): T | undefined {
    return this.elementi.pop();
  }
  get dimensione(): number {
    return this.elementi.length;
  }
}
```
