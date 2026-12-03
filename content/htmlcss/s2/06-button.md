---
title: "Pulsanti"
type: code
xp: 25
---

# Spiegazione
Per un'azione si usa `<button>`, non un link. L'attributo `type="button"` dice che non invia nessun modulo; `disabled` lo rende non cliccabile.

```html
<button type="button">Attacca</button>
<button type="button" disabled>Fuga</button>
```

# Esempio
```html
<button type="button">Gioca</button>
```

# Esercizio
Crea due pulsanti `type="button"`: `Salva` e `Carica`; il secondo deve essere **disabilitato**.

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
const b = all("button");
check("due pulsanti", b.length === 2, "servono 2 <button>");
check("testi", b.map((x) => x.textContent.trim()).join(",") === "Salva,Carica", "i pulsanti: Salva e Carica");
check("tipo button", b.every((x) => x.getAttribute("type") === "button"), "entrambi con type=\"button\"");
check("Carica disabilitato", b[1] && b[1].disabled && !b[0].disabled, "solo Carica deve avere disabled");
```

# Suggerimenti
1. `<button type="button">Salva</button>`
2. Al secondo aggiungi l'attributo `disabled`.

# Soluzione
```html
<button type="button">Salva</button>
<button type="button" disabled>Carica</button>
```
