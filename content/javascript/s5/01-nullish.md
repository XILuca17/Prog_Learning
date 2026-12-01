---
title: Optional chaining e ??
type: predict
xp: 30
---

# Spiegazione
Due operatori moderni rendono il codice più sicuro con i valori mancanti:

- **optional chaining** `?.`: se il valore a sinistra è `null` o `undefined` si ferma e restituisce `undefined`, invece di dare errore. Funziona anche con le chiamate: `obj.metodo?.()` e con gli indici: `arr?.[0]`
- **nullish coalescing** `??`: restituisce il valore di destra solo se quello di sinistra è `null` o `undefined`

Attenzione alla differenza con `||`, che scatta con **tutti** i valori "falsy" (`0`, `""`, `false`, `NaN`):

```javascript
0 || 10    // 10
0 ?? 10    // 0
```

Esistono anche le assegnazioni `??=`, `||=` e `&&=`.

# Esempio
```javascript
const utente = { profilo: { citta: null } };
console.log(utente.profilo?.citta ?? "sconosciuta");   // sconosciuta
console.log(utente.indirizzo?.via);                    // undefined
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```javascript
const cfg = { volume: 0, tema: "", lingua: null, audio: { attivo: false } };
console.log(cfg.volume || 50, cfg.volume ?? 50);
console.log(cfg.tema || "scuro", cfg.tema ?? "scuro");
console.log(cfg.lingua ?? "it", cfg.video?.qualita ?? "auto");
console.log(cfg.audio?.attivo, cfg.saluta?.() ?? "nessun metodo");
cfg.lingua ??= "en";
cfg.volume ||= 30;
console.log(cfg.lingua, cfg.volume);
```

# Suggerimenti
1. `||` scarta anche `0` e la stringa vuota; `??` scarta solo `null` e `undefined`.
2. `cfg.video` non esiste: `?.` restituisce `undefined` e poi `??` usa "auto". Lo stesso vale per un metodo che non esiste chiamato con `?.()`.
3. `??=` assegna solo se il valore è `null`/`undefined`; `||=` assegna se è falsy (e 0 lo è).

# Soluzione
```
50 0
scuro 
it auto
false nessun metodo
en 30
```
