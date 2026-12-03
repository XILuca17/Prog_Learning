---
title: "Parametri"
type: code
xp: 25
---

# Spiegazione
I **parametri** sono i valori passati alla funzione, tra le parentesi:

```javascript
function saluta(nome) {
  console.log(`Ciao ${nome}!`);
}
saluta("Ada");
```

# Esempio
```javascript
function ripeti(parola, volte) {
  console.log(parola.repeat(volte));
}
ripeti("ah", 3);
```

# Esercizio
Definisci `presenta(nome, classe)` che stampa ad esempio `Sono Ada, la maga`, poi chiamala con `"Ada"` e `"maga"`.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
check("stampa giusta", OUTPUT.includes("Sono Ada, la maga"), "atteso: Sono Ada, la maga");
const righe = [];
const vecchio = console.log;
console.log = (s) => righe.push(s);
presenta("Bob", "spia");
console.log = vecchio;
check("usa i parametri", righe.includes("Sono Bob, la spia"), "con Bob e spia deve stampare: Sono Bob, la spia");
```

# Suggerimenti
1. Due parametri: `function presenta(nome, classe)`.
2. Usa una template string.

# Soluzione
```javascript
function presenta(nome, classe) {
  console.log(`Sono ${nome}, la ${classe}`);
}
presenta("Ada", "maga");
```
