---
title: Oggetti in profondità
type: code
xp: 30
---

# Spiegazione
Gli oggetti JavaScript sono coppie chiave-valore molto flessibili:

```javascript
const nome = "Ada";
const chiave = "livello";
const eroe = {
  nome,                 // abbreviazione di nome: nome
  [chiave]: 3,          // chiave calcolata
  saluta() {            // metodo abbreviato
    return `Ciao, sono ${this.nome}`;
  },
};
```

Funzioni utili:

- `Object.keys(o)`, `Object.values(o)`, `Object.entries(o)` → array di chiavi, valori o coppie
- `Object.fromEntries(coppie)` → il contrario di `entries`
- `"x" in o` o `o.hasOwnProperty("x")` → la chiave esiste?
- `delete o.x` → rimuove una proprietà

# Esempio
```javascript
const prezzi = { mela: 1, pera: 2 };
const doppi = Object.fromEntries(Object.entries(prezzi).map(([k, v]) => [k, v * 2]));
console.log(doppi);   // { mela: 2, pera: 4 }
```

# Esercizio
Scrivi:

1. `mappaValori(obj, f)` → un nuovo oggetto con gli stessi tasti e i valori trasformati da `f`
2. `filtraChiavi(obj, chiavi)` → un nuovo oggetto con solo le chiavi indicate (quelle che esistono)
3. `inverti(obj)` → chiavi e valori scambiati

# Codice
```javascript
function mappaValori(obj, f) {}

function filtraChiavi(obj, chiavi) {}

function inverti(obj) {}
```

# Test
```javascript
eq("mappa valori", mappaValori({ a: 1, b: 2 }, (v) => v * 10), { a: 10, b: 20 });
eq("filtra", filtraChiavi({ a: 1, b: 2, c: 3 }, ["a", "c", "z"]), { a: 1, c: 3 });
eq("inverti", inverti({ uno: "1", due: "2" }), { 1: "uno", 2: "due" });
const orig = { x: 1 };
mappaValori(orig, (v) => v + 1);
eq("originale intatto", orig, { x: 1 });
```

# Suggerimenti
1. Combina `Object.entries`, `map` e `Object.fromEntries`.
2. Per filtrare: `Object.entries(obj).filter(([k]) => chiavi.includes(k))`.
3. Per invertire, nel `map` restituisci `[v, k]`.

# Soluzione
```javascript
function mappaValori(obj, f) {
  return Object.fromEntries(Object.entries(obj).map(([k, v]) => [k, f(v)]));
}

function filtraChiavi(obj, chiavi) {
  return Object.fromEntries(Object.entries(obj).filter(([k]) => chiavi.includes(k)));
}

function inverti(obj) {
  return Object.fromEntries(Object.entries(obj).map(([k, v]) => [v, k]));
}
```
