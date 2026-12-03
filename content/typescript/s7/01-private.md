---
title: "public e private"
type: code
xp: 25
---

# Spiegazione
In TypeScript le proprietà delle classi si dichiarano con il loro tipo. `private` le rende accessibili **solo dentro la classe**:

```typescript
class Conto {
  private saldo: number = 0;
  deposita(x: number): void { this.saldo += x; }
  get disponibile(): number { return this.saldo; }
}
new Conto().saldo;   // errore: è private
```

# Esempio
```typescript
class Segreto {
  private codice = 42;
  rivela(): number { return this.codice; }
}
console.log(new Segreto().rivela());
```

# Esercizio
Scrivi la classe `Salvadanaio` con il campo `private monete: number` (parte da 0), il metodo `inserisci(n: number): void` (ignora i numeri non positivi) e il getter `totale`.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
const s = new Salvadanaio();
s.inserisci(5);
s.inserisci(-3);
eq("totale", s.totale, 5);
// @ts-expect-error: monete è private
s.monete;
```

# Suggerimenti
1. `private monete: number = 0;`
2. Il getter: `get totale(): number { return this.monete; }`.

# Soluzione
```typescript
class Salvadanaio {
  private monete: number = 0;

  inserisci(n: number): void {
    if (n > 0) this.monete += n;
  }

  get totale(): number {
    return this.monete;
  }
}
```
