---
title: Box model e unità
type: fill
xp: 30
---

# Spiegazione
La larghezza **reale** di un elemento dipende da `box-sizing`:

- `content-box` (predefinito): `width` è solo il contenuto; padding e bordo si **aggiungono**
- `border-box`: `width` comprende anche padding e bordo (molto più comodo; quasi tutti i siti lo impostano per tutti gli elementi)

Le **unità** di misura:

| Unità | Relativa a |
|---|---|
| `px` | pixel |
| `%` | il contenitore |
| `em` | la dimensione del testo dell'elemento |
| `rem` | la dimensione del testo della radice (di solito 16px) |
| `vw` / `vh` | 1% della larghezza / altezza della finestra |

# Esempio
```css
*, *::before, *::after { box-sizing: border-box; }
.scheda { width: 300px; padding: 20px; border: 5px solid; }  /* resta larga 300px */
```

# Esercizio
Completa il CSS in modo che: la `.scatola` sia larga in tutto **200px** compresi padding (20px) e bordo (5px), il titolo sia `2rem` (cioè 32px) e la colonna `.meta` occupi il 50% della larghezza del contenitore `.riga` (largo 400px).

# Codice
```html
<style>
  .scatola { box-sizing: ___; width: 200px; padding: 20px; border: 5px solid black; }
  h1 { font-size: 2___; }
  .riga { width: 400px; }
  .meta { width: 50___; }
</style>
<div class="scatola">ciao</div>
<h1>Titolo</h1>
<div class="riga"><div class="meta">metà</div></div>
```

# Test
```javascript
check("larghezza totale 200", el(".scatola").getBoundingClientRect().width === 200, "la scatola deve misurare 200px compresi padding e bordo");
check("titolo 32px", css("h1", "font-size") === "32px", "il titolo deve essere 2rem");
check("metà", el(".meta").getBoundingClientRect().width === 200, ".meta deve occupare il 50% di .riga");
```

# Suggerimenti
1. Il valore di `box-sizing` che include padding e bordo è `border-box`.
2. L'unità relativa alla dimensione del testo della radice è `rem`.
3. Per la metà del contenitore si usa la percentuale: `%`.

# Soluzione
```html
<style>
  .scatola { box-sizing: border-box; width: 200px; padding: 20px; border: 5px solid black; }
  h1 { font-size: 2rem; }
  .riga { width: 400px; }
  .meta { width: 50%; }
</style>
<div class="scatola">ciao</div>
<h1>Titolo</h1>
<div class="riga"><div class="meta">metà</div></div>
```
