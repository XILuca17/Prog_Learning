---
title: "Campi obbligatori"
type: code
xp: 25
---

# Spiegazione
Il browser può controllare i dati da solo, prima dell'invio:

- `required`: il campo non può restare vuoto
- `minlength` / `maxlength`: lunghezza minima / massima del testo
- `placeholder`: un esempio grigio dentro il campo (non sostituisce la label!)

```html
<input id="pw" type="password" required minlength="8">
```

# Esempio
```html
<input id="codice" type="text" required maxlength="6" placeholder="ABC123">
```

# Esercizio
Crea un campo password `id="pw"` obbligatorio e di almeno 8 caratteri (con label), e un pulsante `<button type="submit">Entra</button>`.

# Codice
```html
<form>
  <!-- scrivi qui -->
</form>
```

# Test
```javascript
const p = el("#pw");
check("password", p && p.type === "password", "serve un input password con id=\"pw\"");
check("obbligatorio", p && p.required, "aggiungi required");
check("minimo 8", p && p.minLength === 8, "aggiungi minlength=\"8\"");
check("label", el("label[for=pw]") !== null, "serve la label");
check("invio", el("form button[type=submit]") && text("form button") === "Entra", "serve il pulsante submit Entra");
```

# Suggerimenti
1. `<input id="pw" type="password" required minlength="8">`
2. Il pulsante va dentro il form.

# Soluzione
```html
<form>
  <label for="pw">Password</label>
  <input id="pw" type="password" required minlength="8">
  <button type="submit">Entra</button>
</form>
```
