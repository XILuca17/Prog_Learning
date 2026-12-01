---
title: In parallelo con Promise.all
type: order
xp: 30
---

# Spiegazione
Per avviare più operazioni **in parallelo** e aspettarle tutte:

- `Promise.all([p1, p2])` → si risolve con l'array dei risultati (nello stesso ordine), oppure si rifiuta al primo errore
- `Promise.allSettled([...])` → aspetta tutte e dice chi è riuscito e chi no
- `Promise.race([...])` → la prima che finisce (risolta o rifiutata)
- `Promise.any([...])` → la prima che **riesce**

```javascript
const [utente, impostazioni] = await Promise.all([caricaUtente(), caricaImpostazioni()]);
```

In parallelo il tempo totale è quello dell'operazione più lenta, non la somma!

# Esempio
```javascript
const attendi = (ms, v) => new Promise((r) => setTimeout(() => r(v), ms));
const piuVeloce = await Promise.race([attendi(20, "lento"), attendi(5, "veloce")]);
console.log(piuVeloce);   // veloce
```

# Esercizio
Riordina le righe di `caricaTutto(ids, carica)`: avvia `carica(id)` per tutti gli id in parallelo, aspetta i risultati con `Promise.allSettled` e restituisce un oggetto con gli elenchi `ok` (valori riusciti) e `errori` (messaggi).

# Codice
```javascript
async function caricaTutto(ids, carica) {
  const esiti = await Promise.allSettled(ids.map((id) => carica(id)));
  const ok = [];
  const errori = [];
  for (const e of esiti) {
    if (e.status === "fulfilled") ok.push(e.value);
    else errori.push(e.reason.message);
  }
  return { ok, errori };
}
```

# Test
```javascript
const carica = (id) => new Promise((res, rej) => setTimeout(() => (id < 0 ? rej(new Error(`id ${id} non valido`)) : res(`dato ${id}`)), 3));
eq("misto", await caricaTutto([1, -2, 3], carica), { ok: ["dato 1", "dato 3"], errori: ["id -2 non valido"] });
eq("vuoto", await caricaTutto([], carica), { ok: [], errori: [] });
```

# Suggerimenti
1. Prima si avviano tutte le operazioni e si aspettano gli esiti, poi si preparano i due array vuoti.
2. Nel ciclo, l'`if` gestisce i riusciti e l'`else` gli errori.
3. Il `return` sta fuori dal ciclo.

# Soluzione
```javascript
async function caricaTutto(ids, carica) {
  const esiti = await Promise.allSettled(ids.map((id) => carica(id)));
  const ok = [];
  const errori = [];
  for (const e of esiti) {
    if (e.status === "fulfilled") ok.push(e.value);
    else errori.push(e.reason.message);
  }
  return { ok, errori };
}
```
