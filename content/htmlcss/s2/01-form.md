---
title: Moduli (form)
type: code
xp: 25
---

# Spiegazione
I **moduli** raccolgono dati dagli utenti:

```html
<form action="/iscriviti" method="post">
  <label for="nome">Nome</label>
  <input id="nome" name="nome" type="text" required>

  <label for="eta">Età</label>
  <input id="eta" name="eta" type="number" min="0" max="120">

  <button type="submit">Invia</button>
</form>
```

- ogni `<input>` dovrebbe avere una `<label>` collegata con `for` = `id` (serve anche ai lettori di schermo)
- `type` cambia il comportamento: `text`, `email`, `password`, `number`, `date`, `checkbox`, `radio`…
- `name` è il nome con cui il dato viene inviato
- `required`, `min`, `max`, `minlength`, `pattern` attivano la validazione automatica del browser

# Esempio
```html
<label><input type="checkbox" name="news"> Voglio la newsletter</label>
```

# Esercizio
Crea un modulo di registrazione con:
1. un campo **email** obbligatorio con `id="email"` e la sua `<label>`
2. un campo **password** con `id="pw"`, la sua `<label>` e lunghezza minima 8
3. un pulsante di tipo `submit`

# Codice
```html
<form>
  <!-- scrivi qui -->

</form>
```

# Test
```javascript
const email = el("#email");
check("campo email", email && email.type === "email", "serve un input type=\"email\" con id=\"email\"");
check("email obbligatoria", email && email.required, "l'email deve avere l'attributo required");
check("label dell'email", el('label[for="email"]') !== null, "serve una <label for=\"email\">");
const pw = el("#pw");
check("campo password", pw && pw.type === "password", "serve un input type=\"password\" con id=\"pw\"");
check("minimo 8 caratteri", pw && pw.minLength === 8, "la password deve avere minlength=\"8\"");
check("label della password", el('label[for="pw"]') !== null, "serve una <label for=\"pw\">");
check("pulsante invio", el('form button[type="submit"], form input[type="submit"]') !== null, "serve un pulsante di tipo submit");
```

# Suggerimenti
1. `<label for="email">Email</label>` e poi `<input id="email" type="email" required>`.
2. Per la password: `<input id="pw" type="password" minlength="8">`.
3. Il pulsante: `<button type="submit">Registrati</button>`.

# Soluzione
```html
<form>
  <label for="email">Email</label>
  <input id="email" name="email" type="email" required>

  <label for="pw">Password</label>
  <input id="pw" name="password" type="password" minlength="8">

  <button type="submit">Registrati</button>
</form>
```
