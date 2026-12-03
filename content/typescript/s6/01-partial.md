---
title: "Partial e Required"
type: code
xp: 25
---

# Spiegazione
TypeScript ha tipi pronti che **trasformano** altri tipi:

- `Partial<T>`: tutte le proprietà diventano opzionali
- `Required<T>`: tutte diventano obbligatorie

```typescript
type Impostazioni = { volume: number; tema: string };
function aggiorna(i: Impostazioni, m: Partial<Impostazioni>): Impostazioni {
  return { ...i, ...m };
}
```

# Esempio
```typescript
type Opz = { a: number; b: number };
const parziale: Partial<Opz> = { a: 1 };
console.log(parziale.b ?? "manca");
```

# Esercizio
Dato il tipo `Config` (già scritto), scrivi `conDefault(c: Partial<Config>): Config` che completa i campi mancanti con `volume: 5` e `muto: false`.

# Codice
```typescript
type Config = { volume: number; muto: boolean };

// scrivi qui conDefault
```

# Test
```typescript
eq("vuota", conDefault({}), { volume: 5, muto: false });
eq("parziale", conDefault({ muto: true }), { volume: 5, muto: true });
```

# Suggerimenti
1. I valori predefiniti prima, poi `...c` li sovrascrive.
2. `return { volume: 5, muto: false, ...c };`

# Soluzione
```typescript
type Config = { volume: number; muto: boolean };

function conDefault(c: Partial<Config>): Config {
  return { volume: 5, muto: false, ...c };
}
```
