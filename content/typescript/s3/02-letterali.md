---
title: "Tipi letterali"
type: code
xp: 25
---

# Spiegazione
Un tipo può essere un **valore preciso**. Unendo più valori ottieni un elenco di scelte ammesse:

```typescript
type Direzione = "nord" | "sud" | "est" | "ovest";
let d: Direzione = "nord";
d = "su";   // errore: non è tra le scelte
```

# Esempio
```typescript
type Taglia = "S" | "M" | "L";
const t: Taglia = "M";
console.log(t);
```

# Esercizio
Definisci il tipo `Rarita` con i valori `"comune"`, `"raro"`, `"epico"` e la funzione `valore(r: Rarita): number` che restituisce 1, 5 o 20.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("comune", valore("comune"), 1);
eq("raro", valore("raro"), 5);
eq("epico", valore("epico"), 20);
// @ts-expect-error: leggendario non esiste
valore("leggendario");
```

# Suggerimenti
1. `type Rarita = "comune" | "raro" | "epico";`
2. Confronta con `===`.

# Soluzione
```typescript
type Rarita = "comune" | "raro" | "epico";

function valore(r: Rarita): number {
  if (r === "comune") return 1;
  if (r === "raro") return 5;
  return 20;
}
```
