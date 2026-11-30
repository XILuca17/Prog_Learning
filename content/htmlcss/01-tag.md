---
title: I primi tag
type: code
xp: 20
---

# Spiegazione
Una pagina HTML è fatta di **tag**: parole tra parentesi angolate che di solito vanno in coppia, uno di apertura e uno di chiusura con la barra `/`.

```html
<h1>Titolo principale</h1>
<p>Un paragrafo di testo.</p>
```

- `<h1>` … `<h6>`: titoli, dal più importante al meno importante
- `<p>`: paragrafo
- `<strong>`: testo importante (grassetto), `<em>`: enfasi (corsivo)

I tag si possono **annidare**: `<p>Ciao <strong>mondo</strong></p>`.

# Esempio
```html
<h1>Il mio diario</h1>
<p>Oggi ho imparato <em>tantissimo</em>!</p>
```

# Esercizio
Crea una pagina con:
1. un titolo `<h1>` con il testo **La mia avventura**
2. un paragrafo `<p>` che contenga la parola **coraggio** dentro un tag `<strong>`

Guarda l'anteprima mentre scrivi!

# Codice
```html
<!-- scrivi qui il tuo HTML -->

```

# Test
```javascript
check("c'è un titolo h1", el("h1") !== null, "manca il tag <h1>");
check("il titolo è giusto", text("h1") === "La mia avventura", "il testo dell'h1 deve essere 'La mia avventura'");
check("c'è un paragrafo", el("p") !== null, "manca il tag <p>");
check("strong dentro il paragrafo", el("p strong") !== null, "metti un <strong> dentro il <p>");
check("la parola coraggio è in grassetto", text("p strong") === "coraggio", "dentro <strong> deve esserci 'coraggio'");
```

# Suggerimenti
1. Il titolo si scrive `<h1>La mia avventura</h1>`.
2. Il paragrafo potrebbe essere: `<p>Serve <strong>coraggio</strong> per partire.</p>`

# Soluzione
```html
<h1>La mia avventura</h1>
<p>Per partire serve <strong>coraggio</strong> e curiosità.</p>
```
