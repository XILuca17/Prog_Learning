---
title: "Boss: l'ufficio iscrizioni"
type: boss
xp: 120
---

# Spiegazione
Per entrare nella gilda serve un modulo perfetto.

# Esempio
```html
<!-- scrivi qui -->
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```html
<form>
  <!-- scrivi qui -->
</form>
```

# Fase 1
Nel form crea i campi `nome` (testo, obbligatorio, almeno 2 caratteri) ed `email` (email, obbligatoria), con `id` uguali al nome e le label.

# Test 1
```javascript
const n = el("form #nome");
check("nome", n && n.type === "text" && n.required && n.minLength === 2, "nome: text, required, minlength 2");
const e = el("form #email");
check("email", e && e.type === "email" && e.required, "email: type email e required");
check("label", el("label[for=nome]") && el("label[for=email]"), "le due label");
```

# Suggerimenti 1
1. `<input id="nome" type="text" required minlength="2">`
2. Una label per ciascuno.

# Fase 2
Aggiungi un `<select id="classe">` con almeno 3 classi e un gruppo di radio `name="livello"` con value `principiante` ed `esperto`.

# Test 2
```javascript
check("classi", el("select#classe") && el("select#classe").options.length >= 3, "un select classe con almeno 3 option");
const r = all("input[type=radio][name=livello]").map((x) => x.value).sort().join(",");
check("livello", r === "esperto,principiante", "due radio name=livello: principiante ed esperto");
```

# Suggerimenti 2
1. Il select con le sue `<option>`.
2. Stesso `name` per i radio.

# Fase 3
Aggiungi una checkbox **obbligatoria** `id="privacy"` con label e il pulsante `<button type="submit">Iscriviti</button>`.

# Test 3
```javascript
const p = el("#privacy");
check("privacy", p && p.type === "checkbox" && p.required, "checkbox privacy con required");
check("label", el("label[for=privacy]") !== null, "la label della privacy");
check("invio", el("form button[type=submit]") && /Iscriviti/.test(text("form button[type=submit]")), "pulsante submit Iscriviti");
```

# Suggerimenti 3
1. `<input id="privacy" type="checkbox" required>`
2. Il pulsante alla fine del form.

# Suggerimenti
1. `<input id="nome" type="text" required minlength="2">`
2. Una label per ciascuno.

# Soluzione
```html
<form>
  <label for="nome">Nome</label>
  <input id="nome" type="text" required minlength="2">

  <label for="email">Email</label>
  <input id="email" type="email" required>

  <label for="classe">Classe</label>
  <select id="classe">
    <option value="mago">Mago</option>
    <option value="guerriero">Guerriero</option>
    <option value="ladro">Ladro</option>
  </select>

  <input id="princ" type="radio" name="livello" value="principiante">
  <label for="princ">Principiante</label>
  <input id="esp" type="radio" name="livello" value="esperto">
  <label for="esp">Esperto</label>

  <input id="privacy" type="checkbox" required>
  <label for="privacy">Accetto la privacy</label>

  <button type="submit">Iscriviti</button>
</form>
```
