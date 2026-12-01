---
title: Errori asincroni
type: bug
xp: 30
---

# Spiegazione
Con `async/await` gli errori si gestiscono con il normale `try/catch`:

```javascript
async function carica() {
  try {
    const dati = await leggi();
    return dati;
  } catch (e) {
    return `errore: ${e.message}`;
  } finally {
    console.log("fine caricamento");
  }
}
```

Errori classici:

- dimenticare `await`: il `try/catch` non vede l'errore, che "scappa" più tardi
- non restituire la Promise in un `.then`: la catena non aspetta
- un `async` senza `try/catch` restituisce una Promise **rifiutata**

# Esempio
```javascript
async function sicuro(f, predefinito) {
  try {
    return await f();
  } catch {
    return predefinito;
  }
}
```

# Esercizio
`conRiprova(f, tentativi)` deve chiamare la funzione asincrona `f`; se fallisce riprova, fino a `tentativi` volte in totale. Se tutti i tentativi falliscono, deve rifiutarsi con l'**ultimo** errore. Correggi i bug.

# Codice
```javascript
async function conRiprova(f, tentativi) {
  let ultimoErrore;
  for (let i = 0; i < tentativi; i++) {
    try {
      return f();
    } catch (e) {
      ultimoErrore = e;
    }
  }
  return ultimoErrore;
}
```

# Test
```javascript
let chiamate = 0;
const instabile = async () => {
  chiamate++;
  if (chiamate < 3) throw new Error(`fallito ${chiamate}`);
  return "ok";
};
eq("riesce al terzo", await conRiprova(instabile, 5), "ok");
eq("tre chiamate", chiamate, 3);
const sempreRotto = async () => { throw new Error("rotto"); };
const esito = await conRiprova(sempreRotto, 2).then(() => "risolta", (e) => e.message);
eq("rifiuta con l'ultimo errore", esito, "rotto");
```

# Suggerimenti
1. `return f()` restituisce la Promise senza aspettarla: il `catch` non vedrà mai l'errore. Serve `return await f()`.
2. Alla fine bisogna **lanciare** l'errore (`throw`), non restituirlo.

# Soluzione
```javascript
async function conRiprova(f, tentativi) {
  let ultimoErrore;
  for (let i = 0; i < tentativi; i++) {
    try {
      return await f();
    } catch (e) {
      ultimoErrore = e;
    }
  }
  throw ultimoErrore;
}
```
