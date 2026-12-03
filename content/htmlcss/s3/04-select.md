---
title: "Menu a tendina: select"
type: code
xp: 25
---

# Spiegazione
`<select>` mostra un menu di scelte, ognuna in un `<option>`. Il `value` è il dato inviato, il testo è quello mostrato; `selected` sceglie quella iniziale.

```html
<label for="classe">Classe</label>
<select id="classe">
  <option value="mago">Mago</option>
  <option value="ladro" selected>Ladro</option>
</select>
```

# Esempio
```html
<select id="mondo">
  <option value="1">Foresta</option>
  <option value="2">Deserto</option>
</select>
```

# Esercizio
Crea un `<select id="difficolta">` (con label) con le opzioni `facile`, `normale`, `difficile` (value in minuscolo), con `normale` selezionata all'inizio.

# Codice
```html
<form>
  <!-- scrivi qui -->
</form>
```

# Test
```javascript
const s = el("select#difficolta");
check("select", s !== null, "serve <select id=\"difficolta\">");
check("opzioni", s && [...s.options].map((o) => o.value).join(",") === "facile,normale,difficile", "tre option con value facile, normale, difficile");
check("normale iniziale", s && s.value === "normale", "normale deve avere selected");
check("label", el("label[for=difficolta]") !== null, "serve la label");
```

# Suggerimenti
1. Tre `<option value="...">` dentro il select.
2. `selected` sull'opzione normale.

# Soluzione
```html
<form>
  <label for="difficolta">Difficoltà</label>
  <select id="difficolta">
    <option value="facile">Facile</option>
    <option value="normale" selected>Normale</option>
    <option value="difficile">Difficile</option>
  </select>
</form>
```
