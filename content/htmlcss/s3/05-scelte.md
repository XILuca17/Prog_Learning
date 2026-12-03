---
title: "Caselle e scelte: checkbox e radio"
type: code
xp: 25
---

# Spiegazione
- `type="checkbox"`: una casella sì/no (`checked` = spuntata)
- `type="radio"`: una scelta tra più opzioni; i radio dello **stesso gruppo** hanno lo stesso `name`, così se ne può scegliere uno solo

```html
<input id="news" type="checkbox"> <label for="news">Newsletter</label>

<input id="m" type="radio" name="taglia" value="M"> <label for="m">M</label>
<input id="l" type="radio" name="taglia" value="L"> <label for="l">L</label>
```

# Esempio
```html
<input id="audio" type="checkbox" checked>
<label for="audio">Audio attivo</label>
```

# Esercizio
Crea una checkbox `id="regole"` (label `Accetto le regole`) e un gruppo di 2 radio con `name="squadra"` e value `rossi` e `blu`, ognuno con la sua label.

# Codice
```html
<form>
  <!-- scrivi qui -->
</form>
```

# Test
```javascript
check("checkbox", el("#regole") && el("#regole").type === "checkbox", "serve una checkbox con id=\"regole\"");
check("label checkbox", text("label[for=regole]") === "Accetto le regole", "label: Accetto le regole");
const r = all("input[type=radio][name=squadra]");
check("due radio", r.length === 2, "servono 2 radio con name=\"squadra\"");
check("valori", r.map((x) => x.value).sort().join(",") === "blu,rossi", "value rossi e blu");
check("label radio", r.every((x) => x.id && el(`label[for=${x.id}]`)), "ogni radio ha un id e la sua label");
```

# Suggerimenti
1. Stesso `name="squadra"` per i due radio.
2. Ogni input ha un `id` diverso e una label con `for`.

# Soluzione
```html
<form>
  <input id="regole" type="checkbox">
  <label for="regole">Accetto le regole</label>

  <input id="rossi" type="radio" name="squadra" value="rossi">
  <label for="rossi">Rossi</label>
  <input id="blu" type="radio" name="squadra" value="blu">
  <label for="blu">Blu</label>
</form>
```
