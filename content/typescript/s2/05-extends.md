---
title: "Estendere un'interfaccia"
type: code
xp: 25
---

# Spiegazione
Un'interfaccia può **estendere** un'altra e aggiungere proprietà:

```typescript
interface Entita { nome: string }
interface Mostro extends Entita { livello: number }

const m: Mostro = { nome: "Slime", livello: 2 };
```

# Esempio
```typescript
interface Base { id: number }
interface Utente extends Base { email: string }
const u: Utente = { id: 1, email: "a@b.it" };
console.log(u.id);
```

# Esercizio
Definisci `Personaggio` con `nome` (string) e `Mago extends Personaggio` con `mana` (number). Poi `descrivi(m: Mago): string` che restituisce ad esempio `"Merlino (50 mana)"`.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("descrizione", descrivi({ nome: "Merlino", mana: 50 }), "Merlino (50 mana)");
const p: Personaggio = { nome: "Ada" };
// @ts-expect-error: a un Personaggio manca il mana
descrivi(p);
```

# Suggerimenti
1. `interface Mago extends Personaggio { mana: number }`
2. Template string con `m.nome` e `m.mana`.

# Soluzione
```typescript
interface Personaggio {
  nome: string;
}

interface Mago extends Personaggio {
  mana: number;
}

function descrivi(m: Mago): string {
  return `${m.nome} (${m.mana} mana)`;
}
```
