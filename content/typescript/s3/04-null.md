---
title: "null e undefined"
type: code
xp: 25
---

# Spiegazione
In modalità `strict` un valore che può mancare va dichiarato: `string | null` o `string | undefined`. Prima di usarlo bisogna controllarlo:

```typescript
function iniziale(nome: string | null): string {
  if (nome === null) return "?";
  return nome[0];
}
```

Scorciatoie: `x?.prop` (se `x` manca dà `undefined`) e `x ?? riserva`.

# Esempio
```typescript
const utente: { nome: string } | null = null;
console.log(utente?.nome ?? "ospite");
```

# Esercizio
Scrivi `trovaPrezzo(listino: Record<string, number>, cosa: string): number | null`: il prezzo, oppure `null` se manca. Poi `prezzoOZero(listino, cosa)` che usa la prima e restituisce 0 al posto di `null`.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("trovato", trovaPrezzo({ mela: 2 }, "mela"), 2);
eq("mancante", trovaPrezzo({ mela: 2 }, "pera"), null);
eq("zero", prezzoOZero({}, "x"), 0);
```

# Suggerimenti
1. Tipo di ritorno `number | null`.
2. Nella seconda funzione usa `??`.

# Soluzione
```typescript
function trovaPrezzo(listino: Record<string, number>, cosa: string): number | null {
  return cosa in listino ? listino[cosa] : null;
}

function prezzoOZero(listino: Record<string, number>, cosa: string): number {
  return trovaPrezzo(listino, cosa) ?? 0;
}
```
