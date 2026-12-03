---
title: "Oggetti: chiave → valore"
type: code
xp: 25
---

# Spiegazione
Un **oggetto** raggruppa dati con un nome (proprietà), tra graffe:

```javascript
const eroe = { nome: "Ada", livello: 7 };
eroe.nome;          // "Ada"
eroe.oro = 50;      // aggiunge una proprietà
eroe.livello += 1;  // modifica
```

# Esempio
```javascript
const capitali = { Italia: "Roma", Francia: "Parigi" };
console.log(capitali.Francia);
```

# Esercizio
Crea l'oggetto `drago` con `nome: "Fiamma"` e `vita: 100`, poi aggiungi la proprietà `elemento` con valore `"fuoco"` e togli 30 alla vita.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("drago", drago, { nome: "Fiamma", vita: 70, elemento: "fuoco" });
```

# Suggerimenti
1. Crea l'oggetto con le graffe.
2. Poi `drago.elemento = "fuoco";` e `drago.vita -= 30;`.

# Soluzione
```javascript
const drago = { nome: "Fiamma", vita: 100 };
drago.elemento = "fuoco";
drago.vita -= 30;
```
