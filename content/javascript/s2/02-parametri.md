---
title: Parametri e arrow function
type: code
xp: 25
---

# Spiegazione
I parametri delle funzioni possono avere **valori predefiniti** e raccogliere il resto degli argomenti con **rest**:

```javascript
function saluta(nome = "amico", ...titoli) {
  return `Ciao ${titoli.join(" ")} ${nome}`.trim();
}
```

Le **arrow function** sono una forma breve:

```javascript
const doppio = (n) => n * 2;              // ritorno implicito
const somma = (a, b) => { return a + b; }; // con il corpo tra graffe serve return
const crea = () => ({ vuoto: true });     // per restituire un oggetto servono le tonde
```

Si può anche destrutturare direttamente nei parametri: `function area({ base, altezza }) { ... }`.

# Esempio
```javascript
const media = (...n) => n.length ? n.reduce((a, b) => a + b) / n.length : 0;
console.log(media(4, 6, 8));   // 6
```

# Esercizio
Scrivi con le arrow function:

1. `potenza(base, esponente = 2)`
2. `massimoDi(...numeri)` → il massimo, oppure `null` se non passi numeri
3. `descrivi({ nome, eta = "?" })` → la stringa `"nome (eta)"`

# Codice
```javascript
// scrivi qui le tre funzioni

```

# Test
```javascript
eq("potenza predefinita", potenza(5), 25);
eq("potenza 3", potenza(2, 3), 8);
eq("massimo", massimoDi(3, 9, 1), 9);
eq("massimo senza numeri", massimoDi(), null);
eq("descrivi", descrivi({ nome: "Ada", eta: 36 }), "Ada (36)");
eq("descrivi senza età", descrivi({ nome: "Bob" }), "Bob (?)");
```

# Suggerimenti
1. `const potenza = (base, esponente = 2) => base ** esponente;`
2. Con i rest, `numeri` è un array: controlla `numeri.length` e usa `Math.max(...numeri)`.
3. `const descrivi = ({ nome, eta = "?" }) => `${nome} (${eta})`;`

# Soluzione
```javascript
const potenza = (base, esponente = 2) => base ** esponente;
const massimoDi = (...numeri) => (numeri.length ? Math.max(...numeri) : null);
const descrivi = ({ nome, eta = "?" }) => `${nome} (${eta})`;
```
