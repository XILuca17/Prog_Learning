---
title: Classi e modificatori
type: fill
xp: 30
---

# Spiegazione
TypeScript aggiunge alle classi dei **modificatori di accesso**:

- `public` (predefinito): accessibile ovunque
- `private`: solo dentro la classe
- `protected`: dentro la classe e nelle sottoclassi
- `readonly`: si assegna solo nel costruttore

Le **parameter properties** dichiarano e assegnano un campo direttamente nel costruttore:

```typescript
class Utente {
  constructor(public readonly id: number, private password: string) {}
  verifica(p: string): boolean { return p === this.password; }
}
```

A differenza dei campi `#privati` di JavaScript, `private` è controllato solo dal compilatore.

# Esempio
```typescript
class Contatore {
  private valore = 0;
  incrementa(): number { return ++this.valore; }
}
```

# Esercizio
Completa la classe `Termostato`: la temperatura minima e massima non cambiano mai, la temperatura attuale si legge da fuori ma si cambia solo con `alza` e `abbassa` (sempre entro i limiti).

# Codice
```typescript
class Termostato {
  private _attuale: number;

  constructor(___ readonly minimo: number, public ___ massimo: number, iniziale: number) {
    this._attuale = Math.min(massimo, Math.max(minimo, iniziale));
  }

  get attuale(): number {
    return this.___;
  }

  alza(gradi = 1): number {
    this._attuale = Math.min(this.massimo, this._attuale + gradi);
    return this._attuale;
  }

  abbassa(gradi = 1): number {
    this._attuale = Math.___(this.minimo, this._attuale - gradi);
    return this._attuale;
  }
}
```

# Test
```typescript
const t = new Termostato(16, 28, 30);
eq("iniziale limitata", t.attuale, 28);
eq("abbassa", t.abbassa(5), 23);
eq("alza oltre il massimo", t.alza(100), 28);
eq("abbassa oltre il minimo", t.abbassa(100), 16);
eq("limiti", [t.minimo, t.massimo], [16, 28]);
```

# Suggerimenti
1. I limiti sono parameter properties pubbliche e di sola lettura: `public readonly`.
2. Il getter restituisce il campo privato `_attuale`.
3. Abbassando non si deve scendere sotto il minimo: serve `Math.max`.

# Soluzione
```typescript
class Termostato {
  private _attuale: number;

  constructor(public readonly minimo: number, public readonly massimo: number, iniziale: number) {
    this._attuale = Math.min(massimo, Math.max(minimo, iniziale));
  }

  get attuale(): number {
    return this._attuale;
  }

  alza(gradi = 1): number {
    this._attuale = Math.min(this.massimo, this._attuale + gradi);
    return this._attuale;
  }

  abbassa(gradi = 1): number {
    this._attuale = Math.max(this.minimo, this._attuale - gradi);
    return this._attuale;
  }
}
```
