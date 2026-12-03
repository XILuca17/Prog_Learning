---
title: "Il testo: dimensione, peso, allineamento"
type: code
xp: 25
---

# Spiegazione
Proprietà del testo:

| Proprietà | Esempio |
|---|---|
| `font-size` | `24px` |
| `font-weight` | `bold` (o `700`) |
| `text-align` | `center` |
| `font-family` | `monospace` |

# Esempio
```html
<style>
  .centro {
    text-align: center;
    font-size: 32px;
  }
</style>

<h2 class="centro">Fine</h2>
```

# Esercizio
Stile del `.titolo`: dimensione `28px`, grassetto, centrato, carattere `monospace`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<h1 class="titolo">PixelCode</h1>
```

# Test
```javascript
check("dimensione", css(".titolo", "font-size") === "28px", "font-size: 28px");
check("grassetto", Number(css(".titolo", "font-weight")) >= 700, "font-weight: bold");
check("centrato", css(".titolo", "text-align") === "center", "text-align: center");
check("monospace", /monospace/.test(css(".titolo", "font-family")), "font-family: monospace");
```

# Suggerimenti
1. Quattro dichiarazioni nella regola `.titolo`.
2. `font-weight: bold;`

# Soluzione
```html
<style>
  .titolo {
    font-size: 28px;
    font-weight: bold;
    text-align: center;
    font-family: monospace;
  }
</style>

<h1 class="titolo">PixelCode</h1>
```
