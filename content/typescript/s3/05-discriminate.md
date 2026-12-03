---
title: "Unioni discriminate"
type: code
xp: 25
---

# Spiegazione
Quando gli oggetti di un'unione hanno una proprietà comune con valori letterali diversi (il **discriminante**), un `switch` su di essa restringe tutto l'oggetto:

```typescript
type Forma =
  | { tipo: "cerchio"; raggio: number }
  | { tipo: "quadrato"; lato: number };

function area(f: Forma): number {
  switch (f.tipo) {
    case "cerchio": return Math.PI * f.raggio ** 2;
    case "quadrato": return f.lato ** 2;
  }
}
```

# Esempio
```typescript
type Esito = { ok: true; valore: number } | { ok: false; errore: string };
const e: Esito = { ok: false, errore: "rotto" };
if (!e.ok) console.log(e.errore);
```

# Esercizio
Definisci il tipo `Azione` = `{ tipo: "cura"; punti: number }` oppure `{ tipo: "danno"; punti: number; critico: boolean }`, e `applica(vita: number, a: Azione): number` (il danno critico vale doppio).

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("cura", applica(50, { tipo: "cura", punti: 10 }), 60);
eq("danno", applica(50, { tipo: "danno", punti: 10, critico: false }), 40);
eq("critico", applica(50, { tipo: "danno", punti: 10, critico: true }), 30);
// @ts-expect-error: alla cura non serve critico, ma al danno sì
applica(1, { tipo: "danno", punti: 1 });
```

# Suggerimenti
1. Due oggetti nel tipo, uniti da `|`.
2. Uno `switch (a.tipo)`: nel caso `"danno"` puoi usare `a.critico`.

# Soluzione
```typescript
type Azione = { tipo: "cura"; punti: number } | { tipo: "danno"; punti: number; critico: boolean };

function applica(vita: number, a: Azione): number {
  switch (a.tipo) {
    case "cura":
      return vita + a.punti;
    case "danno":
      return vita - (a.critico ? a.punti * 2 : a.punti);
  }
}
```
