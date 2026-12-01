---
title: JSON e copie profonde
type: order
xp: 30
---

# Spiegazione
**JSON** (JavaScript Object Notation) è il formato con cui i programmi si scambiano dati:

```javascript
const testo = JSON.stringify({ nome: "Ada", tag: ["x"] });   // '{"nome":"Ada","tag":["x"]}'
const dati = JSON.parse(testo);                              // di nuovo un oggetto
JSON.stringify(obj, null, 2);                                // con rientri, leggibile
```

Copiare un oggetto con lo spread `{ ...obj }` fa una **copia superficiale**: gli oggetti annidati restano condivisi! Per una **copia profonda** si usa `structuredClone(obj)` (oppure `JSON.parse(JSON.stringify(obj))`, che però perde date, funzioni e `undefined`).

# Esempio
```javascript
const a = { punti: { oro: 1 } };
const b = { ...a };
b.punti.oro = 99;
console.log(a.punti.oro);   // 99: era condiviso!
```

# Esercizio
Riordina le righe di `aggiornaSalvataggio(json, livello)`: legge un salvataggio in JSON, crea una copia profonda, aggiunge il livello completato all'elenco (se non c'è già) e restituisce il nuovo JSON, senza toccare l'oggetto originale.

# Codice
```javascript
function aggiornaSalvataggio(json, livello) {
  const originale = JSON.parse(json);
  const copia = structuredClone(originale);
  if (!copia.completati.includes(livello)) {
    copia.completati.push(livello);
  }
  return JSON.stringify(copia);
}
```

# Test
```javascript
eq("aggiunge", aggiornaSalvataggio('{"nome":"Ada","completati":[1]}', 2), '{"nome":"Ada","completati":[1,2]}');
eq("non duplica", aggiornaSalvataggio('{"nome":"Ada","completati":[1]}', 1), '{"nome":"Ada","completati":[1]}');
```

# Suggerimenti
1. Prima si legge il JSON con `JSON.parse`, poi si copia.
2. L'`if` contiene il `push` e si chiude prima del `return`.

# Soluzione
```javascript
function aggiornaSalvataggio(json, livello) {
  const originale = JSON.parse(json);
  const copia = structuredClone(originale);
  if (!copia.completati.includes(livello)) {
    copia.completati.push(livello);
  }
  return JSON.stringify(copia);
}
```
