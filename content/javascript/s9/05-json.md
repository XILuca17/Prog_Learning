---
title: "Testo e dati: JSON"
type: code
xp: 25
---

# Spiegazione
**JSON** è il formato di testo per scambiare dati (salvataggi, server…):

```javascript
const testo = JSON.stringify({ nome: "Ada", lv: 3 });  // '{"nome":"Ada","lv":3}'
const dati = JSON.parse(testo);                         // di nuovo un oggetto
```

`JSON.parse` lancia un errore se il testo non è JSON valido.

# Esempio
```javascript
const s = JSON.stringify([1, 2]);
console.log(s, JSON.parse(s).length);
```

# Esercizio
Definisci `caricaSalvataggio(testo)`: restituisce l'oggetto letto con `JSON.parse`; se il testo non è valido restituisce `{ livello: 1 }`.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("valido", caricaSalvataggio('{"livello":7}'), { livello: 7 });
eq("rotto", caricaSalvataggio("{livello"), { livello: 1 });
```

# Suggerimenti
1. `JSON.parse(testo)` dentro un `try`.
2. Nel `catch` restituisci `{ livello: 1 }`.

# Soluzione
```javascript
function caricaSalvataggio(testo) {
  try {
    return JSON.parse(testo);
  } catch (e) {
    return { livello: 1 };
  }
}
```
