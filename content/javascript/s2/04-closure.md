---
title: Closure e funzioni di ordine superiore
type: bug
xp: 30
---

# Spiegazione
Una **closure** è una funzione che ricorda le variabili dell'ambiente in cui è stata creata:

```javascript
function creaContatore() {
  let n = 0;
  return () => ++n;      // ricorda n anche dopo che creaContatore è finita
}
const conta = creaContatore();
conta(); conta();        // 2
```

Una funzione di **ordine superiore** riceve o restituisce altre funzioni (come `map`, `filter`, o un decoratore fatto in casa).

Attenzione a `var` nei cicli: è condivisa tra i giri. Con `let` ogni giro ha la sua variabile.

# Esempio
```javascript
const unaVolta = (f) => {
  let fatto = false;
  return (...args) => {
    if (fatto) return undefined;
    fatto = true;
    return f(...args);
  };
};
```

# Esercizio
Correggi i bug:

- `creaMoltiplicatori(n)` deve restituire un array di `n` funzioni: la funzione in posizione `i` moltiplica per `i`
- `limita(f, max)` deve restituire una versione di `f` che si può chiamare al massimo `max` volte (dopo restituisce `null`)

# Codice
```javascript
function creaMoltiplicatori(n) {
  const funzioni = [];
  for (var i = 0; i < n; i++) {
    funzioni.push((x) => x * i);
  }
  return funzioni;
}

function limita(f, max) {
  return (...args) => {
    let chiamate = 0;
    if (chiamate >= max) return null;
    chiamate++;
    return f(...args);
  };
}
```

# Test
```javascript
const m = creaMoltiplicatori(3);
eq("per 0", m[0](10), 0);
eq("per 2", m[2](10), 20);
const due = limita((a, b) => a + b, 2);
eq("prima", due(1, 1), 2);
eq("seconda", due(2, 2), 4);
eq("terza: bloccata", due(3, 3), null);
```

# Suggerimenti
1. Con `var` c'è un'unica `i` per tutto il ciclo, che alla fine vale `n`: usa `let`.
2. Il contatore `chiamate` deve sopravvivere tra una chiamata e l'altra: va dichiarato **fuori** dalla funzione restituita.

# Soluzione
```javascript
function creaMoltiplicatori(n) {
  const funzioni = [];
  for (let i = 0; i < n; i++) {
    funzioni.push((x) => x * i);
  }
  return funzioni;
}

function limita(f, max) {
  let chiamate = 0;
  return (...args) => {
    if (chiamate >= max) return null;
    chiamate++;
    return f(...args);
  };
}
```
