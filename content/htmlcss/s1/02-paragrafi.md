---
title: "Paragrafi"
type: code
xp: 25
---

# Spiegazione
Il testo normale va nei **paragrafi** `<p>`. Il browser ignora gli a capo nel codice: ogni paragrafo è un blocco separato.

```html
<p>Questo è il primo paragrafo.</p>
<p>E questo è il secondo.</p>
```

# Esempio
```html
<h1>Ricetta</h1>
<p>Mescola gli ingredienti.</p>
<p>Cuoci per 20 minuti.</p>
```

# Esercizio
Sotto il titolo `Il drago`, scrivi **due paragrafi**: `Vive in montagna.` e `Ama l'oro.`

# Codice
```html
<h1>Il drago</h1>
<!-- scrivi qui -->
```

# Test
```javascript
const p = all("p");
check("due paragrafi", p.length === 2, "servono 2 tag <p>");
check("primo", p[0] && p[0].textContent.trim() === "Vive in montagna.", "il primo paragrafo: Vive in montagna.");
check("secondo", p[1] && p[1].textContent.trim() === "Ama l'oro.", "il secondo paragrafo: Ama l'oro.");
check("titolo", text("h1") === "Il drago");
```

# Suggerimenti
1. Un `<p>...</p>` per ogni paragrafo.
2. Il titolo resta in `<h1>`.

# Soluzione
```html
<h1>Il drago</h1>
<p>Vive in montagna.</p>
<p>Ama l'oro.</p>
```
