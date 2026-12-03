---
title: "Boss: il magazzino generico"
type: boss
xp: 120
---

# Spiegazione
Il magazziniere conserva qualsiasi cosa, ma senza perdere i tipi.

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
Scrivi `raggruppa<T, K extends keyof T>(lista: T[], k: K): Map<T[K], T[]>`: raggruppa gli oggetti per il valore della proprietà `k`.

# Test 1
```typescript
const g = raggruppa([{ t: "a", n: 1 }, { t: "b", n: 2 }, { t: "a", n: 3 }], "t");
eq("gruppo a", g.get("a"), [{ t: "a", n: 1 }, { t: "a", n: 3 }]);
eq("gruppi", g.size, 2);
```

# Suggerimenti 1
1. Parti da `new Map<T[K], T[]>()`.
2. Per ogni oggetto: se la chiave manca crea l'array, poi `push`.

# Fase 2
Scrivi la classe `Magazzino<T extends { id: number }>` con `aggiungi(x: T): void`, `trova(id: number): T | undefined` e `tutti(): T[]`.

# Test 2
```typescript
const m = new Magazzino<{ id: number; nome: string }>();
m.aggiungi({ id: 1, nome: "spada" });
m.aggiungi({ id: 2, nome: "arco" });
eq("trova", m.trova(2)?.nome, "arco");
eq("manca", m.trova(9), undefined);
eq("tutti", m.tutti().length, 2);
```

# Suggerimenti 2
1. Un `private elementi: T[] = [];`.
2. `trova` usa `this.elementi.find((x) => x.id === id)`.

# Fase 3
Aggiungi al `Magazzino` il metodo `aggiorna(id: number, modifiche: Partial<T>): boolean` che applica le modifiche all'elemento (restituisce false se non esiste). `Partial<T>` è `T` con tutte le proprietà opzionali.

# Test 3
```typescript
const m2 = new Magazzino<{ id: number; nome: string }>();
m2.aggiungi({ id: 1, nome: "spada" });
eq("aggiornato", m2.aggiorna(1, { nome: "spadone" }), true);
eq("nome nuovo", m2.trova(1)?.nome, "spadone");
eq("inesistente", m2.aggiorna(5, {}), false);
```

# Suggerimenti 3
1. Trova l'indice con `findIndex`.
2. Sostituisci con `{ ...this.elementi[i], ...modifiche }`.

# Suggerimenti
1. Parti da `new Map<T[K], T[]>()`.
2. Per ogni oggetto: se la chiave manca crea l'array, poi `push`.

# Soluzione
```typescript
function raggruppa<T, K extends keyof T>(lista: T[], k: K): Map<T[K], T[]> {
  const m = new Map<T[K], T[]>();
  for (const x of lista) {
    const chiave = x[k];
    if (!m.has(chiave)) m.set(chiave, []);
    m.get(chiave)!.push(x);
  }
  return m;
}

class Magazzino<T extends { id: number }> {
  private elementi: T[] = [];

  aggiungi(x: T): void {
    this.elementi.push(x);
  }

  trova(id: number): T | undefined {
    return this.elementi.find((x) => x.id === id);
  }

  tutti(): T[] {
    return [...this.elementi];
  }

  aggiorna(id: number, modifiche: Partial<T>): boolean {
    const i = this.elementi.findIndex((x) => x.id === id);
    if (i === -1) return false;
    this.elementi[i] = { ...this.elementi[i], ...modifiche };
    return true;
  }
}
```
