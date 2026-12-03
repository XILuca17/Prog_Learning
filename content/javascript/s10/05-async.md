---
title: "async e await"
type: code
xp: 25
---

# Spiegazione
`async` rende una funzione asincrona; dentro, `await` **aspetta** una Promise come se fosse un valore normale:

```javascript
async function carica() {
  const dati = await scarica();
  return dati.length;
}
```

Gli errori di una Promise si gestiscono con il solito `try/catch`.

# Esempio
```javascript
const dopo = (v) => new Promise((r) => setTimeout(() => r(v), 5));
async function main() {
  const a = await dopo(2);
  console.log(a * 10);
}
main();
```

# Esercizio
Data `scarica(id)` (già scritta, restituisce una Promise), definisci `async function nomeUtente(id)` che restituisce il nome in maiuscolo; se `scarica` fallisce restituisce `"anonimo"`.

# Codice
```javascript
const scarica = (id) => new Promise((ok, ko) => setTimeout(() => (id > 0 ? ok({ nome: "ada" }) : ko(new Error("non trovato"))), 5));

// scrivi qui nomeUtente
```

# Test
```javascript
eq("trovato", await nomeUtente(1), "ADA");
eq("errore", await nomeUtente(-1), "anonimo");
```

# Suggerimenti
1. `const u = await scarica(id);` dentro un `try`.
2. Nel `catch` restituisci `"anonimo"`.

# Soluzione
```javascript
const scarica = (id) => new Promise((ok, ko) => setTimeout(() => (id > 0 ? ok({ nome: "ada" }) : ko(new Error("non trovato"))), 5));

async function nomeUtente(id) {
  try {
    const u = await scarica(id);
    return u.nome.toUpperCase();
  } catch (e) {
    return "anonimo";
  }
}
```
