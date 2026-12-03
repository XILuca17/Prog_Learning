---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti della bottega. Scrivi tutto nello stesso editor, una fase dopo l'altra.

# Esempio
```javascript
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```javascript
// scrivi qui
```

# Fase 1
Crea le costanti `prezzo = 12` e `quantita = 5`, poi `totale` con il loro prodotto.

# Test 1
```javascript
eq("totale", totale, 60);
```

# Suggerimenti 1
1. `const totale = prezzo * quantita;`
2. Definisci le costanti prima di usarle.

# Fase 2
Il cliente paga `pagato = 100`. Calcola `resto`, poi quante monete da 20 (`monete20`, con `Math.floor`) e quanto avanza (`avanzo`, con `%`).

# Test 2
```javascript
eq("resto", resto, 40);
eq("monete da 20", monete20, 2);
eq("avanzo", avanzo, 0);
```

# Suggerimenti 2
1. `const resto = pagato - totale;`
2. `Math.floor(resto / 20)` e `resto % 20`.

# Fase 3
Stampa lo scontrino esattamente così: `5 pozioni x 12 = 60, resto 40`, con una template string.

# Test 3
```javascript
check("scontrino", OUTPUT.includes("5 pozioni x 12 = 60, resto 40"), "atteso: 5 pozioni x 12 = 60, resto 40");
```

# Suggerimenti 3
1. `console.log(`${quantita} pozioni x ${prezzo} = ${totale}, resto ${resto}`);`
2. Controlla spazi e virgola.

# Suggerimenti
1. `const totale = prezzo * quantita;`
2. Definisci le costanti prima di usarle.

# Soluzione
```javascript
const prezzo = 12;
const quantita = 5;
const totale = prezzo * quantita;
const pagato = 100;
const resto = pagato - totale;
const monete20 = Math.floor(resto / 20);
const avanzo = resto % 20;
console.log(`${quantita} pozioni x ${prezzo} = ${totale}, resto ${resto}`);
```
