---
title: "Boss: il Re Spettro dei tipi"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss di TypeScript mette insieme classi, interfacce e generici.

# Esempio
```typescript
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```typescript
// scrivi qui
```

# Fase 1
Definisci l'interfaccia `Combattente` con `readonly nome: string`, `vita: number` e `attacca(altro: Combattente): void`; poi la classe astratta `Base implements Combattente` con il costruttore `(public readonly nome: string, public vita: number)`, il metodo astratto `forza(): number` e `attacca` che toglie `forza()` alla vita dell'altro (minimo 0).

# Test 1
```typescript
class Prova extends Base {
  forza(): number { return 7; }
}
const a = new Prova("A", 10);
const b = new Prova("B", 10);
a.attacca(b);
eq("colpo", b.vita, 3);
a.attacca(b);
eq("minimo 0", b.vita, 0);
```

# Suggerimenti 1
1. `abstract class Base implements Combattente { ... }`
2. `attacca(altro: Combattente): void { altro.vita = Math.max(0, altro.vita - this.forza()); }`

# Fase 2
Crea `Guerriero extends Base` (forza 8) e `Mago extends Base` con `private mana = 20`: la sua forza è 15 finché ha almeno 10 mana (ogni attacco ne consuma 10), poi 2.

# Test 2
```typescript
const m = new Mago("M", 50);
const bersaglio = new Guerriero("G", 100);
m.attacca(bersaglio);
m.attacca(bersaglio);
m.attacca(bersaglio);
eq("danni del mago", bersaglio.vita, 100 - 15 - 15 - 2);
```

# Suggerimenti 2
1. Nel Mago ridefinisci `attacca` oppure consuma mana in `forza()`.
2. Esempio: `forza(): number { if (this.mana >= 10) { this.mana -= 10; return 15; } return 2; }`.

# Fase 3
Scrivi `torneo<T extends Combattente>(squadra: T[]): T | undefined`: il combattente con più vita (a parità il primo), `undefined` se la squadra è vuota.

# Test 3
```typescript
const sq = [new Guerriero("G", 5), new Mago("M", 9), new Guerriero("H", 9)];
eq("vince", torneo(sq)?.nome, "M");
eq("vuota", torneo([]), undefined);
```

# Suggerimenti 3
1. Un ciclo che tiene il migliore.
2. Aggiorna solo se la vita è strettamente maggiore.

# Suggerimenti
1. `abstract class Base implements Combattente { ... }`
2. `attacca(altro: Combattente): void { altro.vita = Math.max(0, altro.vita - this.forza()); }`

# Soluzione
```typescript
interface Combattente {
  readonly nome: string;
  vita: number;
  attacca(altro: Combattente): void;
}

abstract class Base implements Combattente {
  constructor(public readonly nome: string, public vita: number) {}
  abstract forza(): number;
  attacca(altro: Combattente): void {
    altro.vita = Math.max(0, altro.vita - this.forza());
  }
}

class Guerriero extends Base {
  forza(): number {
    return 8;
  }
}

class Mago extends Base {
  private mana = 20;
  forza(): number {
    if (this.mana >= 10) {
      this.mana -= 10;
      return 15;
    }
    return 2;
  }
}

function torneo<T extends Combattente>(squadra: T[]): T | undefined {
  let migliore: T | undefined;
  for (const c of squadra) if (!migliore || c.vita > migliore.vita) migliore = c;
  return migliore;
}
```
