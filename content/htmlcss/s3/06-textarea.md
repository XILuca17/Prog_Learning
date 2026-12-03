---
title: "Testo lungo: textarea"
type: code
xp: 25
---

# Spiegazione
Per un testo su più righe si usa `<textarea>`, che **ha** il tag di chiusura. `rows` ne decide l'altezza in righe.

```html
<label for="msg">Messaggio</label>
<textarea id="msg" rows="4"></textarea>
```

# Esempio
```html
<textarea id="diario" rows="3"></textarea>
```

# Esercizio
Crea una `<textarea id="storia">` con label `La tua storia`, `rows="5"` e `maxlength="500"`, più un pulsante di invio.

# Codice
```html
<form>
  <!-- scrivi qui -->
</form>
```

# Test
```javascript
const t = el("textarea#storia");
check("textarea", t !== null, "serve <textarea id=\"storia\">");
check("righe", t && t.rows === 5, "rows=\"5\"");
check("limite", t && t.maxLength === 500, "maxlength=\"500\"");
check("label", text("label[for=storia]") === "La tua storia", "label: La tua storia");
check("invio", el("form button[type=submit]") !== null, "serve un pulsante submit");
```

# Suggerimenti
1. `<textarea id="storia" rows="5" maxlength="500"></textarea>`
2. Non dimenticare la chiusura `</textarea>`.

# Soluzione
```html
<form>
  <label for="storia">La tua storia</label>
  <textarea id="storia" rows="5" maxlength="500"></textarea>
  <button type="submit">Invia</button>
</form>
```
