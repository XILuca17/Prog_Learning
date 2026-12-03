---
title: "Dizionari tipizzati: Record"
type: code
xp: 25
---

# Spiegazione
Per un oggetto usato come dizionario (chiavi qualsiasi, valori dello stesso tipo) si usa `Record<Chiave, Valore>`:

```typescript
const prezzi: Record<string, number> = { mela: 1, pera: 2 };
prezzi["kiwi"] = 3;
```

# Esempio
```typescript
const voti: Record<string, number> = { Ada: 9 };
voti["Bob"] = 7;
console.log(Object.keys(voti).length);
```

# Esercizio
Scrivi `contaParole(frase: string): Record<string, number>` che conta quante volte compare ogni parola.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("conteggi", contaParole("il gatto e il topo"), { il: 2, gatto: 1, e: 1, topo: 1 });
```

# Suggerimenti
1. Crea `const c: Record<string, number> = {};`.
2. `c[p] = (c[p] ?? 0) + 1;`

# Soluzione
```typescript
function contaParole(frase: string): Record<string, number> {
  const c: Record<string, number> = {};
  for (const p of frase.split(" ")) c[p] = (c[p] ?? 0) + 1;
  return c;
}
```
