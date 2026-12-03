---
title: "Tipi mappati"
type: code
xp: 25
---

# Spiegazione
Un **tipo mappato** costruisce un nuovo tipo passando per ogni chiave di un altro:

```typescript
type Flag<T> = { [K in keyof T]: boolean };

type Eroe = { nome: string; vita: number };
type EroeFlag = Flag<Eroe>;   // { nome: boolean; vita: boolean }
```

È così che sono fatti `Partial`, `Readonly` e gli altri.

# Esempio
```typescript
type Testi<T> = { [K in keyof T]: string };
const t: Testi<{ a: number }> = { a: "uno" };
console.log(t.a);
```

# Esercizio
Definisci il tipo mappato `Errori<T>` che per ogni chiave di `T` ha un valore `string | null`, e `valida(u: { nome: string; eta: number }): Errori<{ nome: string; eta: number }>` (nome vuoto → `"obbligatorio"`, età negativa → `"non valida"`, altrimenti `null`).

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("valido", valida({ nome: "Ada", eta: 3 }), { nome: null, eta: null });
eq("non valido", valida({ nome: "", eta: -1 }), { nome: "obbligatorio", eta: "non valida" });
// @ts-expect-error: manca la chiave eta
const e: Errori<{ nome: string; eta: number }> = { nome: null };
```

# Suggerimenti
1. `type Errori<T> = { [K in keyof T]: string | null };`
2. Restituisci un oggetto con entrambe le chiavi.

# Soluzione
```typescript
type Errori<T> = { [K in keyof T]: string | null };

function valida(u: { nome: string; eta: number }): Errori<{ nome: string; eta: number }> {
  return {
    nome: u.nome === "" ? "obbligatorio" : null,
    eta: u.eta < 0 ? "non valida" : null,
  };
}
```
