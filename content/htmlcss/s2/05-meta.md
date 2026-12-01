---
title: La testa della pagina
type: code
xp: 25
---

# Spiegazione
La `<head>` contiene informazioni **sulla** pagina, che non si vedono direttamente:

```html
<head>
  <meta charset="utf-8">                                         <!-- caratteri accentati corretti -->
  <meta name="viewport" content="width=device-width, initial-scale=1">  <!-- fondamentale sui telefoni -->
  <title>Il mio sito</title>                                     <!-- titolo della scheda -->
  <meta name="description" content="Descrizione per i motori di ricerca">
  <link rel="stylesheet" href="stile.css">                        <!-- CSS esterno -->
  <link rel="icon" href="icona.png">
</head>
```

Senza il meta **viewport**, sui telefoni la pagina viene mostrata in miniatura come su un computer.

# Esempio
```html
<!DOCTYPE html>
<html lang="it">
  <head><meta charset="utf-8"><title>Prova</title></head>
  <body><p>Ciao</p></body>
</html>
```

# Esercizio
Scrivi una pagina completa con `<html lang="it">` e una `<head>` che contenga: il charset `utf-8`, il meta viewport corretto, il titolo **Gilda dei pixel** e una descrizione. Nel `<body>` metti un `<h1>`.

# Codice
```html
<!DOCTYPE html>

```

# Test
```javascript
check("lingua italiana", document.documentElement.lang === "it", "serve <html lang=\"it\">");
check("charset", document.characterSet.toLowerCase() === "utf-8" && el('meta[charset]') !== null, "serve <meta charset=\"utf-8\">");
const vp = el('meta[name="viewport"]');
check("viewport", vp && /width=device-width/.test(vp.content), "serve il meta viewport con width=device-width");
check("titolo", document.title === "Gilda dei pixel", "il titolo deve essere 'Gilda dei pixel'");
const d = el('meta[name="description"]');
check("descrizione", d && d.content.trim().length > 0, "serve un meta description non vuoto");
check("h1", el("body h1") !== null, "serve un <h1> nel body");
```

# Suggerimenti
1. Dopo il doctype: `<html lang="it">`, poi `<head>` … `</head>` e `<body>` … `</body>`.
2. `<meta name="viewport" content="width=device-width, initial-scale=1">`
3. `<meta name="description" content="...">` e `<title>Gilda dei pixel</title>`.

# Soluzione
```html
<!DOCTYPE html>
<html lang="it">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Gilda dei pixel</title>
    <meta name="description" content="Il sito della gilda dei programmatori in pixel art">
  </head>
  <body>
    <h1>Benvenuti nella gilda</h1>
  </body>
</html>
```
