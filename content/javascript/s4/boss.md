---
title: "Boss: il server lento"
type: boss
xp: 150
---

# Spiegazione
Il Server delle Nebbie risponde quando vuole e a volte sbaglia. Per batterlo dovrai dominare il codice asincrono: **Promise, async/await, timeout, parallelo e gestione degli errori**.

# Esempio
```javascript
const attendi = (ms) => new Promise((r) => setTimeout(r, ms));
await attendi(5);
```

# Esercizio
Costruisci tre strumenti per parlare con il server.

# Codice
```javascript
function conTimeout(promessa, ms) {}

async function inLotti(funzioni, dimensione) {}

function memoizzaAsync(f) {}
```

# Fase 1
`conTimeout(promessa, ms)` restituisce una Promise che si comporta come `promessa`, ma se non finisce entro `ms` millisecondi si rifiuta con un `Error("timeout")`.

# Test 1
```javascript
const dopo = (ms, v) => new Promise((r) => setTimeout(() => r(v), ms));
eq("in tempo", await conTimeout(dopo(2, "ok"), 50), "ok");
const esito = await conTimeout(dopo(80, "tardi"), 5).then((v) => v, (e) => e.message);
eq("scaduto", esito, "timeout");
```

# Fase 2
`inLotti(funzioni, dimensione)` riceve un array di funzioni che restituiscono Promise e le esegue a gruppi di `dimensione` in parallelo (un gruppo alla volta). Restituisce tutti i risultati nell'ordine originale.

# Test 2
```javascript
let attivi = 0;
let massimo = 0;
const lavoro = (v) => async () => {
  attivi++;
  massimo = Math.max(massimo, attivi);
  await new Promise((r) => setTimeout(r, 3));
  attivi--;
  return v * 10;
};
eq("risultati in ordine", await inLotti([1, 2, 3, 4, 5].map(lavoro), 2), [10, 20, 30, 40, 50]);
eq("mai più di 2 insieme", massimo, 2);
```

# Fase 3
`memoizzaAsync(f)` restituisce una versione di `f` (asincrona, con un solo argomento) che ricorda i risultati: se viene chiamata di nuovo con lo stesso argomento, anche **mentre** la prima chiamata è ancora in corso, non richiama `f` ma riusa la stessa Promise. Se la Promise fallisce, va dimenticata (così si potrà riprovare).

# Test 3
```javascript
let chiamate = 0;
const lento = async (x) => { chiamate++; await new Promise((r) => setTimeout(r, 3)); if (x < 0) throw new Error("no"); return x * 2; };
const veloce = memoizzaAsync(lento);
const [a, b] = await Promise.all([veloce(5), veloce(5)]);
eq("stesso risultato", [a, b], [10, 10]);
eq("una sola chiamata", chiamate, 1);
await veloce(-1).catch(() => {});
await veloce(-1).catch(() => {});
eq("gli errori non restano in memoria", chiamate, 3);
```

# Suggerimenti
1. In `conTimeout` usa `Promise.race` tra la promessa e una nuova Promise che fa `reject(new Error("timeout"))` dentro un `setTimeout`.
2. In `inLotti` usa un ciclo `for` con passo `dimensione`, `slice` per prendere il gruppo e `await Promise.all(gruppo.map((f) => f()))`.
3. In `memoizzaAsync` tieni una `Map` argomento → Promise; aggiungi un `.catch` che cancella la voce (`cache.delete(x)`) e rilancia l'errore.

# Soluzione
```javascript
function conTimeout(promessa, ms) {
  const scadenza = new Promise((_, reject) => setTimeout(() => reject(new Error("timeout")), ms));
  return Promise.race([promessa, scadenza]);
}

async function inLotti(funzioni, dimensione) {
  const risultati = [];
  for (let i = 0; i < funzioni.length; i += dimensione) {
    const gruppo = funzioni.slice(i, i + dimensione);
    risultati.push(...(await Promise.all(gruppo.map((f) => f()))));
  }
  return risultati;
}

function memoizzaAsync(f) {
  const cache = new Map();
  return (x) => {
    if (!cache.has(x)) {
      const p = f(x).catch((e) => {
        cache.delete(x);
        throw e;
      });
      cache.set(x, p);
    }
    return cache.get(x);
  };
}
```
