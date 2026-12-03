---
title: "Grassetto e corsivo"
type: code
xp: 25
---

# Spiegazione
Dentro un testo puoi dare importanza ad alcune parole:

- `<strong>` = **importante** (di solito in grassetto)
- `<em>` = *enfasi* (di solito in corsivo)

```html
<p>Non toccare il <strong>pulsante rosso</strong>, <em>davvero</em>.</p>
```

I tag si possono mettere uno dentro l'altro, ma vanno chiusi nell'ordine giusto.

# Esempio
```html
<p>La pozione è <strong>molto</strong> potente.</p>
```

# Esercizio
Scrivi il paragrafo `Attenzione: il ponte è fragile` con la parola `Attenzione` in `<strong>` e la parola `fragile` in `<em>`.

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
check("strong", text("p strong") === "Attenzione", "Attenzione va dentro <strong>");
check("em", text("p em") === "fragile", "fragile va dentro <em>");
check("frase completa", text("p") === "Attenzione: il ponte è fragile", "il paragrafo deve dire: Attenzione: il ponte è fragile");
```

# Suggerimenti
1. Tutto dentro un solo `<p>`.
2. `<p><strong>Attenzione</strong>: il ponte è <em>fragile</em></p>`

# Soluzione
```html
<p><strong>Attenzione</strong>: il ponte è <em>fragile</em></p>
```
