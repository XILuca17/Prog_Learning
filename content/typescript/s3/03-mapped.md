---
title: Tipi mappati e condizionali
type: predict
xp: 35
---

# Spiegazione
I **tipi mappati** creano un tipo nuovo trasformando ogni proprietà di un altro:

```typescript
type Opzionale<T> = { [K in keyof T]?: T[K] };          // come Partial
type Getter<T> = { [K in keyof T as `get${Capitalize<string & K>}`]: () => T[K] };
```

I **tipi condizionali** scelgono un tipo in base a una condizione, come un `?:` per i tipi:

```typescript
type ÈStringa<T> = T extends string ? "sì" : "no";
type A = ÈStringa<"ciao">;   // "sì"
type ElementoDi<T> = T extends (infer E)[] ? E : T;   // infer "estrae" un tipo
```

I **template literal types** costruiscono tipi stringa: `` type Evento = `on${Capitalize<"click" | "focus">}` `` → `"onClick" | "onFocus"`.

Tutto questo esiste solo durante la compilazione: nel JavaScript finale i tipi spariscono.

# Esempio
```typescript
type Flag<T> = { [K in keyof T]: boolean };
const visibile: Flag<{ nome: string; eta: number }> = { nome: true, eta: false };
```

# Esercizio
I tipi qui sotto servono solo a controllare il codice; il programma stampa dei valori normali. Prevedi esattamente l'output.

# Codice
```typescript
type Impostazioni = { volume: number; muto: boolean; tema: string };
type Predefiniti<T> = { [K in keyof T]: T[K] };

const base: Predefiniti<Impostazioni> = { volume: 5, muto: false, tema: "scuro" };
type ChiaviNumeriche<T> = { [K in keyof T]: T[K] extends number ? K : never }[keyof T];
const chiave: ChiaviNumeriche<Impostazioni> = "volume";

type Evento = `cambia${Capitalize<keyof Impostazioni & string>}`;
const eventi: Evento[] = ["cambiaVolume", "cambiaTema"];

console.log(Object.keys(base).length, chiave);
console.log(eventi.map((e) => e.length).join(" "));
console.log(typeof base.muto, base[chiave] * 2);
```

# Suggerimenti
1. A runtime `base` è un normale oggetto con 3 proprietà; `chiave` vale `"volume"`.
2. "cambiaVolume" ha 12 caratteri, "cambiaTema" 10.
3. `base[chiave]` è il volume (5).

# Soluzione
```
3 volume
12 10
boolean 10
```
