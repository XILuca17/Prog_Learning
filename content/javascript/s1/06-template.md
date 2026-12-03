---
title: "Valori nel testo: template string"
type: code
xp: 25
---

# Spiegazione
Per inserire valori dentro un testo si usano i **backtick** `` ` `` e `${...}`:

```javascript
const nome = "Ada";
const livello = 7;
console.log(`${nome} è al livello ${livello}`);
```

Dentro `${ }` puoi fare calcoli: `${livello + 1}`.

# Esempio
```javascript
const oro = 30;
console.log(`Hai ${oro} monete, il doppio è ${oro * 2}`);
```

# Esercizio
Con `eroe = "Luna"` e `livello = 4`, stampa esattamente `Luna è al livello 4, prossimo: 5` usando una template string.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
check("frase giusta", OUTPUT.trim() === "Luna è al livello 4, prossimo: 5", "atteso: Luna è al livello 4, prossimo: 5");
```

# Suggerimenti
1. Usa i backtick, non le virgolette.
2. Il livello successivo è `${livello + 1}`.

# Soluzione
```javascript
const eroe = "Luna";
const livello = 4;
console.log(`${eroe} è al livello ${livello}, prossimo: ${livello + 1}`);
```
