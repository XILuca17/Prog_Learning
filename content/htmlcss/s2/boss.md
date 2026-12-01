---
title: "Boss: il modulo d'iscrizione"
type: boss
xp: 120
---

# Spiegazione
Lo Scriba Severo accetta nella gilda solo chi compila un modulo **perfetto**: semantico, accessibile e con la validazione del browser. Usa tutto ciò che hai imparato su form, tabelle e accessibilità.

# Esempio
```html
<fieldset>
  <legend>Classe</legend>
  <label><input type="radio" name="classe" value="mago"> Mago</label>
</fieldset>
```

# Esercizio
Costruisci la pagina di iscrizione alla gilda dentro un `<main>`.

# Codice
```html
<main>

</main>
```

# Fase 1
Crea un `<form>` con: un campo nome (`id="nome"`, obbligatorio) con `<label>`, un campo età (`id="eta"`, `type="number"`, minimo 10) con `<label>` e un pulsante `submit`.

# Test 1
```javascript
check("form nel main", el("main form") !== null, "serve un <form> dentro <main>");
check("nome obbligatorio", el("#nome") && el("#nome").required && el('label[for="nome"]'), "serve #nome obbligatorio con la sua label");
const eta = el("#eta");
check("età", eta && eta.type === "number" && eta.min === "10" && el('label[for="eta"]'), "serve #eta di tipo number con min=\"10\" e la sua label");
check("invio", el('form [type="submit"]') !== null, "serve un pulsante submit");
```

# Fase 2
Aggiungi al modulo un `<fieldset>` con `<legend>Classe</legend>` e tre pulsanti radio con lo stesso `name="classe"` (valori `mago`, `guerriero`, `ladro`), ognuno dentro la sua `<label>`; il primo deve essere selezionato (`checked`).

# Test 2
```javascript
check("fieldset", el("form fieldset legend") && text("form fieldset legend") === "Classe", "serve un fieldset con legend 'Classe'");
const radio = all('fieldset input[type="radio"]');
check("tre radio", radio.length === 3 && radio.every((r) => r.name === "classe"), "servono 3 radio con name=\"classe\"");
check("valori", radio.map((r) => r.value).join(",") === "mago,guerriero,ladro", "i valori devono essere mago, guerriero, ladro");
check("dentro le label", radio.every((r) => r.closest("label")), "ogni radio deve stare dentro una <label>");
check("primo selezionato", radio.length > 0 && radio[0].checked, "il primo radio deve essere checked");
```

# Fase 3
Sotto il modulo, sempre nel `<main>`, aggiungi una tabella con `<caption>Iscritti</caption>`, una `thead` con le intestazioni `Nome` e `Classe` e almeno una riga di dati nella `tbody`.

# Test 3
```javascript
check("tabella", text("main table caption") === "Iscritti", "serve una tabella con caption 'Iscritti'");
check("intestazioni", all("main table thead th").map((t) => t.textContent.trim()).join(",") === "Nome,Classe", "le intestazioni devono essere Nome e Classe");
check("righe", all("main table tbody tr").length >= 1 && all("main table tbody tr td").length >= 2, "serve almeno una riga di dati con 2 celle");
```

# Suggerimenti
1. Ogni `<label for="...">` deve corrispondere all'`id` del suo campo.
2. Per i radio: `<label><input type="radio" name="classe" value="mago" checked> Mago</label>`.
3. La tabella va dopo `</form>` ma prima di `</main>`.

# Soluzione
```html
<main>
  <form>
    <label for="nome">Nome</label>
    <input id="nome" name="nome" required>

    <label for="eta">Età</label>
    <input id="eta" name="eta" type="number" min="10">

    <fieldset>
      <legend>Classe</legend>
      <label><input type="radio" name="classe" value="mago" checked> Mago</label>
      <label><input type="radio" name="classe" value="guerriero"> Guerriero</label>
      <label><input type="radio" name="classe" value="ladro"> Ladro</label>
    </fieldset>

    <button type="submit">Iscriviti</button>
  </form>

  <table>
    <caption>Iscritti</caption>
    <thead>
      <tr><th>Nome</th><th>Classe</th></tr>
    </thead>
    <tbody>
      <tr><td>Ada</td><td>Mago</td></tr>
    </tbody>
  </table>
</main>
```
