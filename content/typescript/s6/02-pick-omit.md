---
title: "Pick e Omit"
type: code
xp: 25
---

# Spiegazione
- `Pick<T, "a" | "b">`: solo le proprietà scelte
- `Omit<T, "a">`: tutte tranne quelle indicate

```typescript
type Utente = { id: number; nome: string; password: string };
type Pubblico = Omit<Utente, "password">;   // { id; nome }
type Etichetta = Pick<Utente, "nome">;      // { nome }
```

# Esempio
```typescript
type P = { x: number; y: number; z: number };
const piano: Omit<P, "z"> = { x: 1, y: 2 };
console.log(piano.x + piano.y);
```

# Esercizio
Dato `Utente` (già scritto), definisci `type Pubblico = Omit<Utente, "password">` e `rendiPubblico(u: Utente): Pubblico` che restituisce l'utente senza la password.

# Codice
```typescript
type Utente = { id: number; nome: string; password: string };

// scrivi qui
```

# Test
```typescript
eq("pubblico", rendiPubblico({ id: 1, nome: "Ada", password: "segreta" }), { id: 1, nome: "Ada" });
const p: Pubblico = { id: 2, nome: "Bob" };
// @ts-expect-error: Pubblico non ha password
p.password;
```

# Suggerimenti
1. `type Pubblico = Omit<Utente, "password">;`
2. Costruisci l'oggetto con solo `id` e `nome`.

# Soluzione
```typescript
type Utente = { id: number; nome: string; password: string };

type Pubblico = Omit<Utente, "password">;

function rendiPubblico(u: Utente): Pubblico {
  return { id: u.id, nome: u.nome };
}
```
