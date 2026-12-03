---
title: "Boss: l'archivista delle schede"
type: boss
xp: 120
---

# Spiegazione
L'archivista vuole schede perfettamente descritte.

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
Definisci l'interfaccia `Scheda` con `readonly id` (number), `nome` (string), `tag` (array di string) e `note` opzionale (string).

# Test 1
```typescript
const s: Scheda = { id: 1, nome: "Ada", tag: ["maga"] };
eq("nome", s.nome, "Ada");
// @ts-expect-error: id è readonly
s.id = 2;
// @ts-expect-error: tag è un array di stringhe
const x: Scheda = { id: 2, nome: "B", tag: [1] };
```

# Suggerimenti 1
1. `readonly id: number;` e `note?: string;`
2. `tag: string[];`

# Fase 2
Scrivi `conNota(s: Scheda, nota: string): Scheda`: una nuova scheda con la nota impostata.

# Test 2
```typescript
const base: Scheda = { id: 3, nome: "Bob", tag: [] };
eq("nota", conNota(base, "ok").note, "ok");
eq("originale", base.note, undefined);
```

# Suggerimenti 2
1. Spread: `{ ...s, note: nota }`.
2. Non modificare `s`.

# Fase 3
Scrivi `perTag(schede: Scheda[]): Record<string, string[]>`: per ogni tag, i nomi delle schede che lo hanno.

# Test 3
```typescript
const elenco: Scheda[] = [{ id: 1, nome: "Ada", tag: ["maga", "elfa"] }, { id: 2, nome: "Bob", tag: ["maga"] }];
eq("per tag", perTag(elenco), { maga: ["Ada", "Bob"], elfa: ["Ada"] });
```

# Suggerimenti 3
1. Parti da `const r: Record<string, string[]> = {};`.
2. Per ogni tag: `(r[t] ??= []).push(s.nome)`.

# Suggerimenti
1. `readonly id: number;` e `note?: string;`
2. `tag: string[];`

# Soluzione
```typescript
interface Scheda {
  readonly id: number;
  nome: string;
  tag: string[];
  note?: string;
}

function conNota(s: Scheda, nota: string): Scheda {
  return { ...s, note: nota };
}

function perTag(schede: Scheda[]): Record<string, string[]> {
  const r: Record<string, string[]> = {};
  for (const s of schede) {
    for (const t of s.tag) (r[t] ??= []).push(s.nome);
  }
  return r;
}
```
