---
title: "Tipi di input"
type: code
xp: 25
---

# Spiegazione
L'attributo `type` cambia il campo (e la tastiera sul telefono):

| type | per |
|---|---|
| `email` | indirizzi email |
| `number` | numeri (con `min`, `max`) |
| `password` | testo nascosto |
| `date` | date |

# Esempio
```html
<label for="eta">Età</label>
<input id="eta" type="number" min="0" max="120">
```

# Esercizio
Crea un campo `email` con `id="mail"` e un campo `number` con `id="livello"` che accetta valori da 1 a 99, entrambi con la loro label.

# Codice
```html
<form>
  <!-- scrivi qui -->
</form>
```

# Test
```javascript
const m = el("#mail");
check("email", m && m.type === "email", "serve <input type=\"email\" id=\"mail\">");
const n = el("#livello");
check("number", n && n.type === "number", "serve <input type=\"number\" id=\"livello\">");
check("limiti", n && n.min === "1" && n.max === "99", "min=\"1\" e max=\"99\"");
check("label", el("label[for=mail]") && el("label[for=livello]"), "ogni campo ha la sua label");
```

# Suggerimenti
1. `type="email"` e `type="number"`.
2. I limiti: `min="1" max="99"`.

# Soluzione
```html
<form>
  <label for="mail">Email</label>
  <input id="mail" type="email">

  <label for="livello">Livello</label>
  <input id="livello" type="number" min="1" max="99">
</form>
```
