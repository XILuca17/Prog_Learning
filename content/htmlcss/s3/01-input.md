---
title: "Campi di testo e label"
type: code
xp: 25
---

# Spiegazione
Un modulo (`<form>`) raccoglie dati. Ogni campo `<input>` deve avere una `<label>` collegata: il `for` della label è uguale all'`id` del campo. Così, toccando l'etichetta, si attiva il campo (e i lettori di schermo la leggono).

```html
<form>
  <label for="nome">Nome</label>
  <input id="nome" name="nome" type="text">
</form>
```

# Esempio
```html
<label for="citta">Città</label>
<input id="citta" type="text">
```

# Esercizio
Dentro il form, crea un campo di testo con `id="eroe"` e la sua label `Nome dell'eroe`.

# Codice
```html
<form>
  <!-- scrivi qui -->
</form>
```

# Test
```javascript
const i = el("form input#eroe");
check("campo", i && i.type === "text", "serve un <input type=\"text\" id=\"eroe\"> nel form");
const l = el("label[for=eroe]");
check("label collegata", l && l.textContent.trim() === "Nome dell'eroe", "serve <label for=\"eroe\">Nome dell'eroe</label>");
```

# Suggerimenti
1. `for` della label = `id` dell'input.
2. `<input id="eroe" type="text">`

# Soluzione
```html
<form>
  <label for="eroe">Nome dell'eroe</label>
  <input id="eroe" name="eroe" type="text">
</form>
```
