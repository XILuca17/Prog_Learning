---
title: Tipi unione
type: predict
xp: 25
---

# Spiegazione
Un **tipo unione** dice che un valore può essere di più tipi: `string | number`.

Spesso si usano unioni di **valori letterali** per elencare le scelte possibili:

```typescript
type Direzione = "su" | "giu" | "sinistra" | "destra";
```

Per lavorare con un'unione si **restringe** il tipo con un controllo, ad esempio `typeof x === "string"`: dentro l'`if` TypeScript sa che `x` è una stringa.

# Esempio
```typescript
function lunghezza(x: string | number): number {
  if (typeof x === "string") {
    return x.length;
  }
  return x;
}
console.log(lunghezza("ciao"), lunghezza(7)); // 4 7
```

# Esercizio
Leggi il programma e prevedi esattamente cosa stampa.

# Codice
```typescript
type Mossa = "su" | "giu" | "salta";

function muovi(y: number, m: Mossa): number {
  if (m === "su") return y + 1;
  if (m === "giu") return y - 1;
  return y + 3;
}

let y = 0;
const mosse: Mossa[] = ["su", "salta", "giu", "su"];
for (const m of mosse) {
  y = muovi(y, m);
  console.log(`${m}: ${y}`);
}
```

# Suggerimenti
1. Parti da `y = 0` e applica le mosse una alla volta, stampando dopo ognuna.
2. "su" aggiunge 1, "giu" toglie 1, "salta" aggiunge 3.

# Soluzione
```
su: 1
salta: 4
giu: 3
su: 4
```
