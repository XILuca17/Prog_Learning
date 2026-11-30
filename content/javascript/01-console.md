---
title: Ciao, console!
type: code
xp: 20
---

# Spiegazione
In JavaScript per stampare qualcosa si usa `console.log(...)`. Ogni chiamata stampa una riga.

Le stringhe si scrivono tra virgolette `"…"`, apici `'…'` oppure **backtick** `` `…` ``. Con i backtick puoi inserire valori con `${ }`:

```javascript
const nome = "Ada";
console.log(`Ciao ${nome}!`);
```

Il punto e virgola `;` alla fine delle istruzioni è facoltativo, ma è buona abitudine metterlo.

# Esempio
```javascript
console.log("Prima riga");
console.log(2 + 3);
console.log(`Il risultato è ${10 * 4}`);
```

# Esercizio
Stampa queste due righe, la seconda calcolando `6 * 7` con un template literal (backtick):

```output
JavaScript pronto!
La risposta è 42
```

# Codice
```javascript
// scrivi qui

```

# Output atteso
```
JavaScript pronto!
La risposta è 42
```

# Suggerimenti
1. Ti servono due `console.log`.
2. Per la seconda riga: `` console.log(`La risposta è ${6 * 7}`); ``

# Soluzione
```javascript
console.log("JavaScript pronto!");
console.log(`La risposta è ${6 * 7}`);
```
