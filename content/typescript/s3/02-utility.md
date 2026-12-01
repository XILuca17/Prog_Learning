---
title: I tipi utility
type: fill
xp: 30
---

# Spiegazione
TypeScript include **tipi utility** che trasformano altri tipi:

| Utility | Risultato |
|---|---|
| `Partial<T>` | tutte le proprietà facoltative |
| `Required<T>` | tutte obbligatorie |
| `Readonly<T>` | tutte di sola lettura |
| `Pick<T, "a" \| "b">` | solo alcune proprietà |
| `Omit<T, "a">` | tutte tranne alcune |
| `Record<K, V>` | oggetto con chiavi K e valori V |
| `ReturnType<typeof f>` | il tipo restituito da una funzione |

# Esempio
```typescript
interface Utente { id: number; nome: string; email: string }
type NuovoUtente = Omit<Utente, "id">;
type Modifica = Partial<NuovoUtente>;
const m: Modifica = { email: "ada@pixel.it" };   // ok: tutto facoltativo
```

# Esercizio
Completa i tipi e la funzione `aggiorna`, che applica una modifica parziale a un prodotto senza permettere di cambiare il suo `codice`.

# Codice
```typescript
interface Prodotto {
  codice: string;
  nome: string;
  prezzo: number;
  disponibile: boolean;
}

type Modifica = ___<Omit<Prodotto, "codice">>;
type Listino = ___<string, number>;

function aggiorna(p: Readonly<Prodotto>, m: Modifica): Prodotto {
  return { ...p, ...m };
}

function listino(prodotti: Prodotto[]): Listino {
  const l: Listino = {};
  for (const p of prodotti) l[p.___] = p.prezzo;
  return l;
}
```

# Test
```typescript
const spada: Prodotto = { codice: "S1", nome: "Spada", prezzo: 30, disponibile: true };
eq("aggiorna", aggiorna(spada, { prezzo: 25 }), { codice: "S1", nome: "Spada", prezzo: 25, disponibile: true });
eq("originale intatto", spada.prezzo, 30);
eq("listino", listino([spada, { codice: "P1", nome: "Pozione", prezzo: 5, disponibile: false }]), { Spada: 30, Pozione: 5 });
```

# Suggerimenti
1. "Tutte le proprietà facoltative" si ottiene con `Partial`.
2. Un oggetto con chiavi stringa e valori numerici è un `Record<string, number>`.
3. Il listino usa come chiave il **nome** del prodotto.

# Soluzione
```typescript
interface Prodotto {
  codice: string;
  nome: string;
  prezzo: number;
  disponibile: boolean;
}

type Modifica = Partial<Omit<Prodotto, "codice">>;
type Listino = Record<string, number>;

function aggiorna(p: Readonly<Prodotto>, m: Modifica): Prodotto {
  return { ...p, ...m };
}

function listino(prodotti: Prodotto[]): Listino {
  const l: Listino = {};
  for (const p of prodotti) l[p.nome] = p.prezzo;
  return l;
}
```
