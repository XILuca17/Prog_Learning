---
title: Unioni discriminate
type: fill
xp: 30
---

# Spiegazione
Un'**unione discriminata** è un'unione di oggetti che hanno tutti una proprietà comune con un valore letterale diverso (il "discriminante"). Con uno `switch` su quella proprietà TypeScript sa esattamente con quale caso stai lavorando:

```typescript
type Forma =
  | { tipo: "cerchio"; raggio: number }
  | { tipo: "rettangolo"; base: number; altezza: number };

function area(f: Forma): number {
  switch (f.tipo) {
    case "cerchio": return Math.PI * f.raggio ** 2;   // qui f ha raggio
    case "rettangolo": return f.base * f.altezza;
  }
}
```

Il tipo `never` serve per il **controllo di esaustività**: se aggiungi un nuovo caso e dimentichi di gestirlo, il compilatore se ne accorge.

# Esempio
```typescript
function impossibile(x: never): never {
  throw new Error("caso non gestito: " + JSON.stringify(x));
}
```

# Esercizio
Completa il gestore di azioni di un videogioco.

# Codice
```typescript
type Azione =
  | { tipo: "muovi"; dx: number; dy: number }
  | { tipo: "attacca"; danno: number }
  | { tipo: "aspetta" };

type Stato = { x: number; y: number; nemicoVita: number; turni: number };

function esegui(s: Stato, a: Azione): Stato {
  const dopo = { ...s, turni: s.turni + 1 };
  switch (a.___) {
    case "muovi":
      return { ...dopo, x: s.x + a.dx, y: s.y + a.___ };
    case "attacca":
      return { ...dopo, nemicoVita: Math.max(0, s.nemicoVita - a.___) };
    case "aspetta":
      return dopo;
    default: {
      const controllo: ___ = a;
      return controllo;
    }
  }
}
```

# Test
```typescript
const s: Stato = { x: 0, y: 0, nemicoVita: 10, turni: 0 };
eq("muovi", esegui(s, { tipo: "muovi", dx: 2, dy: -1 }), { x: 2, y: -1, nemicoVita: 10, turni: 1 });
eq("attacca", esegui(s, { tipo: "attacca", danno: 15 }).nemicoVita, 0);
eq("aspetta", esegui(s, { tipo: "aspetta" }).turni, 1);
```

# Suggerimenti
1. Lo `switch` si fa sul discriminante: `tipo`.
2. Nel caso "muovi" lo spostamento verticale è `dy`; nel caso "attacca" si usa `danno`.
3. Nel `default`, dopo aver gestito tutti i casi, il tipo rimasto è `never`.

# Soluzione
```typescript
type Azione =
  | { tipo: "muovi"; dx: number; dy: number }
  | { tipo: "attacca"; danno: number }
  | { tipo: "aspetta" };

type Stato = { x: number; y: number; nemicoVita: number; turni: number };

function esegui(s: Stato, a: Azione): Stato {
  const dopo = { ...s, turni: s.turni + 1 };
  switch (a.tipo) {
    case "muovi":
      return { ...dopo, x: s.x + a.dx, y: s.y + a.dy };
    case "attacca":
      return { ...dopo, nemicoVita: Math.max(0, s.nemicoVita - a.danno) };
    case "aspetta":
      return dopo;
    default: {
      const controllo: never = a;
      return controllo;
    }
  }
}
```
