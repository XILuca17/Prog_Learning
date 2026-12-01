---
title: Raggruppare con reduce
type: order
xp: 30
---

# Spiegazione
`reduce` è il coltellino svizzero degli array: con un **accumulatore** può produrre qualsiasi risultato, anche un oggetto.

```javascript
const conteggi = ["a", "b", "a"].reduce((acc, x) => {
  acc[x] = (acc[x] || 0) + 1;
  return acc;
}, {});
// { a: 2, b: 1 }
```

Ricorda: la funzione deve **sempre restituire** l'accumulatore, e il secondo argomento di `reduce` è il valore iniziale.

Nei browser moderni esiste anche `Object.groupBy(array, f)`, ma saper usare `reduce` ti serve ovunque.

# Esempio
```javascript
const totale = [{ p: 2 }, { p: 5 }].reduce((s, o) => s + o.p, 0);   // 7
```

# Esercizio
Riordina le righe della funzione `raggruppa(lista, chiave)`, che raggruppa gli oggetti in base al valore di una proprietà.

# Codice
```javascript
function raggruppa(lista, chiave) {
  return lista.reduce((gruppi, elemento) => {
    const k = elemento[chiave];
    gruppi[k] = gruppi[k] || [];
    gruppi[k].push(elemento);
    return gruppi;
  }, {});
}
```

# Test
```javascript
const eroi = [{ nome: "Ada", classe: "maga" }, { nome: "Bob", classe: "guerriero" }, { nome: "Cid", classe: "maga" }];
const g = raggruppa(eroi, "classe");
eq("maghe", g.maga.map((e) => e.nome), ["Ada", "Cid"]);
eq("guerrieri", g.guerriero.length, 1);
eq("vuoto", raggruppa([], "x"), {});
```

# Suggerimenti
1. Dentro la funzione di `reduce`: prima leggi la chiave, poi prepara l'array se non esiste, poi aggiungi l'elemento.
2. L'ultima istruzione dentro la funzione è `return gruppi;`.
3. La riga `}, {});` chiude la funzione e passa l'oggetto vuoto iniziale.

# Soluzione
```javascript
function raggruppa(lista, chiave) {
  return lista.reduce((gruppi, elemento) => {
    const k = elemento[chiave];
    gruppi[k] = gruppi[k] || [];
    gruppi[k].push(elemento);
    return gruppi;
  }, {});
}
```
