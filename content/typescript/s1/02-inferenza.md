---
title: "Inferenza: il tipo lo capisce da solo"
type: code
xp: 25
---

# Spiegazione
Spesso non serve scrivere il tipo: TypeScript lo **deduce** dal valore iniziale (*inferenza*).

```typescript
let punti = 10;      // number, dedotto
punti = "dieci";     // errore! è un number
```

Le annotazioni servono soprattutto dove il valore non c'è ancora o non basta a capire.

# Esempio
```typescript
const saluto = "ciao";   // string
console.log(saluto.toUpperCase());
```

# Esercizio
Il codice ha un errore di tipo: una variabile dedotta come `number` riceve una stringa. Correggilo cambiando **il valore assegnato** (non il tipo) perché il totale finale sia `15`.

# Codice
```typescript
let totale = 10;
totale = "15";
```

# Test
```typescript
eq("totale", totale, 15);
```

# Suggerimenti
1. `totale` è dedotto come `number` dal valore iniziale.
2. Assegna il numero `15`, senza virgolette.

# Soluzione
```typescript
let totale = 10;
totale = 15;
```
