---
title: "Boss finale: il motore degli eventi"
type: boss
xp: 200
---

# Spiegazione
L'ultimo guardiano del mondo JavaScript è il **Signore degli Eventi**. Per sconfiggerlo costruirai il cuore di ogni interfaccia web e di Node.js: un **emettitore di eventi**, con classi, Map, Set, closure, errori e Promise.

# Esempio
```javascript
bottone.addEventListener("click", () => console.log("cliccato!"));
```

# Esercizio
La classe `Emettitore` permette di registrare funzioni ("ascoltatori") per un evento e di "emettere" l'evento chiamandole tutte.

# Codice
```javascript
class Emettitore {}
```

# Fase 1
`on(evento, f)` registra un ascoltatore e restituisce una funzione che, chiamata, lo rimuove. `emit(evento, ...dati)` chiama tutti gli ascoltatori dell'evento con i dati, nell'ordine di registrazione, e restituisce quanti ne ha chiamati.

# Test 1
```javascript
const e1 = new Emettitore();
const visti = [];
const togli = e1.on("msg", (a, b) => visti.push(`${a}${b}`));
e1.on("msg", (a) => visti.push(a.toUpperCase()));
eq("emit", e1.emit("msg", "x", "y"), 2);
eq("chiamati in ordine", visti, ["xy", "X"]);
togli();
eq("dopo la rimozione", e1.emit("msg", "z", "!"), 1);
eq("evento senza ascoltatori", e1.emit("vuoto"), 0);
```

# Fase 2
`once(evento, f)` registra un ascoltatore che viene chiamato **una sola volta**. Se un ascoltatore lancia un errore, gli altri devono comunque essere chiamati; alla fine `emit` lancia un `AggregateError` con tutti gli errori raccolti.

# Test 2
```javascript
const e2 = new Emettitore();
let volte = 0;
e2.once("avvio", () => volte++);
e2.emit("avvio");
e2.emit("avvio");
eq("once", volte, 1);
const chiamati = [];
e2.on("rotto", () => { throw new Error("boom"); });
e2.on("rotto", () => chiamati.push("dopo"));
try {
  e2.emit("rotto");
  check("errore aggregato", false, "doveva lanciare AggregateError");
} catch (err) {
  check("errore aggregato", err instanceof AggregateError && err.errors.length === 1, String(err));
}
eq("gli altri chiamati comunque", chiamati, ["dopo"]);
```

# Fase 3
`attendi(evento, ms)` restituisce una Promise che si risolve con l'array dei dati della **prossima** emissione dell'evento; se non arriva entro `ms` millisecondi si rifiuta con `Error("timeout")` e smette di ascoltare.

# Test 3
```javascript
const e3 = new Emettitore();
setTimeout(() => e3.emit("pronto", 1, 2), 3);
eq("attendi", await e3.attendi("pronto", 100), [1, 2]);
const esito = await e3.attendi("mai", 5).then(() => "arrivato", (er) => er.message);
eq("timeout", esito, "timeout");
eq("ascoltatore rimosso dopo il timeout", e3.emit("mai"), 0);
```

# Suggerimenti
1. Usa una `Map` evento → array di funzioni. `on` restituisce `() => { /* filtra via f */ }`. In `emit` scorri una **copia** dell'array (`[...lista]`), perché gli ascoltatori potrebbero rimuoversi mentre li chiami.
2. `once` registra un involucro che prima si toglie (usando la funzione restituita da `on`) e poi chiama `f`. In `emit` metti ogni chiamata in un `try/catch` e raccogli gli errori; alla fine, se ce ne sono, `throw new AggregateError(errori, "...")`.
3. `attendi` crea una `new Promise`: registra un ascoltatore con `once` e avvia un `setTimeout` che rimuove l'ascoltatore e chiama `reject`; quando l'evento arriva, cancella il timer con `clearTimeout`.

# Soluzione
```javascript
class Emettitore {
  #ascoltatori = new Map();

  on(evento, f) {
    if (!this.#ascoltatori.has(evento)) this.#ascoltatori.set(evento, []);
    this.#ascoltatori.get(evento).push(f);
    return () => {
      const lista = this.#ascoltatori.get(evento) || [];
      this.#ascoltatori.set(evento, lista.filter((g) => g !== f));
    };
  }

  once(evento, f) {
    const togli = this.on(evento, (...dati) => {
      togli();
      return f(...dati);
    });
    return togli;
  }

  emit(evento, ...dati) {
    const lista = [...(this.#ascoltatori.get(evento) || [])];
    const errori = [];
    for (const f of lista) {
      try {
        f(...dati);
      } catch (e) {
        errori.push(e);
      }
    }
    if (errori.length) throw new AggregateError(errori, `errori durante "${evento}"`);
    return lista.length;
  }

  attendi(evento, ms) {
    return new Promise((resolve, reject) => {
      const togli = this.once(evento, (...dati) => {
        clearTimeout(timer);
        resolve(dati);
      });
      const timer = setTimeout(() => {
        togli();
        reject(new Error("timeout"));
      }, ms);
    });
  }
}
```
