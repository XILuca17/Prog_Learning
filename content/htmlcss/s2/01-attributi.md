---
title: "id e class"
type: code
xp: 25
---

# Spiegazione
Due attributi servono a **dare un nome** agli elementi (li userai molto con il CSS):

- `id="..."`: un nome **unico** nella pagina
- `class="..."`: un'etichetta che **più elementi** possono condividere (anche più classi separate da spazio)

```html
<p id="intro">Benvenuto!</p>
<p class="nota">Ricorda di salvare.</p>
<p class="nota importante">Non spegnere!</p>
```

# Esempio
```html
<h2 id="inizio">Inizio</h2>
<p class="dialogo">Ciao, viaggiatore.</p>
```

# Esercizio
Scrivi un paragrafo con `id="saluto"` e testo `Benvenuto`, poi due paragrafi con la classe `consiglio`.

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
check("id saluto", text("#saluto") === "Benvenuto", "serve un elemento con id=\"saluto\" e testo Benvenuto");
check("due consigli", all(".consiglio").length === 2, "servono 2 elementi con class=\"consiglio\"");
```

# Suggerimenti
1. `<p id="saluto">Benvenuto</p>`
2. `<p class="consiglio">...</p>` due volte.

# Soluzione
```html
<p id="saluto">Benvenuto</p>
<p class="consiglio">Salva spesso.</p>
<p class="consiglio">Esplora tutto.</p>
```
